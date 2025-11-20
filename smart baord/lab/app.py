from flask import Flask, render_template, request, send_file
from google.cloud import vision
from pptx import Presentation
from pptx.util import Pt
from fpdf import FPDF
import io, os, re

app = Flask(__name__)

# Set Google Cloud credentials
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "  "

# Ensure output directory exists
OUTPUT_DIR = "generated_files"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# --- Utility: Get next file number ---
def get_next_file_number():
    existing_files = os.listdir(OUTPUT_DIR)
    numbers = []
    for fname in existing_files:
        if fname.startswith("example"):
            base = os.path.splitext(fname)[0]
            num_part = base[7:]
            if num_part.isdigit():
                numbers.append(int(num_part))
    return max(numbers, default=0) + 1

# --- Vision API ---
def detect_text(image_stream):
    client = vision.ImageAnnotatorClient()
    image = vision.Image(content=image_stream)
    response = client.document_text_detection(image=image)
    if response.error.message:
        raise Exception(f"API Error: {response.error.message}")
    return response.full_text_annotation.text

# --- Format sentences ---
def format_sentences(text):
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    formatted = []
    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue
        if not sentence[0].isupper():
            sentence = sentence[0].upper() + sentence[1:]
        if sentence[-1] not in '.!?':
            sentence += '.'
        formatted.append(sentence)
    return formatted

# --- PDF Generator ---
def text_to_pdf(text, output_path):
    pdf = FPDF()
    pdf.add_page()

    # Add Unicode font
    pdf.add_font("DejaVu", "", os.path.join("fonts", "DejaVuSans.ttf"), uni=True)
    pdf.set_font("DejaVu", size=12)

    for line in text.split('\n'):
        pdf.multi_cell(0, 10, txt=line.strip())

    pdf.output(output_path)

# --- PPTX Generator ---
def text_to_ppt(text, output_path):
    prs = Presentation()
    slide_layout = prs.slide_layouts[1]
    sentences = format_sentences(text)
    chunk_size = 5
    chunks = [sentences[i:i + chunk_size] for i in range(0, len(sentences), chunk_size)]

    for i, chunk in enumerate(chunks):
        slide = prs.slides.add_slide(slide_layout)
        slide.shapes.title.text = f"Slide {i + 1}"
        textbox = slide.placeholders[1]
        textbox.text = '\n'.join(chunk)
        for paragraph in textbox.text_frame.paragraphs:
            for run in paragraph.runs:
                run.font.size = Pt(18)

    prs.save(output_path)

# --- Flask Routes ---
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if 'image' not in request.files:
            return "No file part"
        
        files = request.files.getlist('image')
        if len(files) == 0:
            return "No files selected"

        file_num = get_next_file_number()
        pdf_filename = f"example{file_num}.pdf"
        ppt_filename = f"example{file_num}.pptx"
        pdf_path = os.path.join(OUTPUT_DIR, pdf_filename)
        ppt_path = os.path.join(OUTPUT_DIR, ppt_filename)

        extracted_text = ""
        for file in files:
            if file.filename:
                image_bytes = file.read()
                try:
                    extracted_text += detect_text(image_bytes) + "\n\n"
                except Exception as e:
                    return f"Error processing {file.filename}: {str(e)}"

        text_to_pdf(extracted_text.strip(), pdf_path)
        text_to_ppt(extracted_text.strip(), ppt_path)

        return render_template("index.html", text=extracted_text, pdf=pdf_filename, ppt=ppt_filename)

    return render_template("index.html")

@app.route('/download/<file_type>/<file_name>')
def download(file_type, file_name):
    file_path = os.path.join(OUTPUT_DIR, file_name)
    return send_file(file_path, as_attachment=True)

# --- Run App ---
if __name__ == '__main__':
    app.run(debug=True)
