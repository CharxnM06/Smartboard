# Handwritten Text Converter

This project allows you to upload multiple images (handwritten or printed text), extracts the text from the images using Google Vision API, and then generates PDF and PPT files with the extracted content. It uses Flask for the web application, Google Vision API for text extraction, and Python libraries (like FPDF and python-pptx) for generating PDF and PPT files.

## Features:
- Upload multiple images.
- Preview images before submission.
- Extract text from the images.
- Generate PDF and PPT files with the extracted text.
- Download the generated PDF and PPT files.

## Requirements

- Python 3.x
- Flask
- Google Cloud Vision API
- FPDF (for generating PDF files)
- python-pptx (for generating PPT files)

## Setup Instructions

### Step 1: Clone the Repository

First, clone this repository to your local machine using:

```bash
Download the file
cd handwritten-text-converter
Step 2: Install Dependencies
Install the required dependencies using pip:

bash
Copy
Edit
pip install -r requirements.txt
The requirements.txt file should include the necessary libraries:

nginx
Copy
Edit
Flask
google-cloud-vision
python-pptx
fpdf
You can generate this requirements.txt file by running:

bash
Copy
Edit
pip freeze > requirements.txt
Step 3: Set Up Google Cloud Vision API
Create a Google Cloud account: If you haven't already, create an account on Google Cloud (https://cloud.google.com/).

Enable the Vision API: Go to the Google Cloud Vision API documentation and enable the Vision API for your project.

Download the service account key: After setting up the Vision API, create a service account key and download the JSON file. Save this JSON file securely.

Set the environment variable for authentication:

Set the path to your service account key in your terminal (change the path to your file's location):

bash
Copy
Edit
export GOOGLE_APPLICATION_CREDENTIALS="path/to/your/service-account-key.json"
Or, if you are using Windows:

bash
Copy
Edit
set GOOGLE_APPLICATION_CREDENTIALS="C:\path\to\your\service-account-key.json"
Step 4: Run the Flask Application
Navigate to the project folder and run the Flask app:

bash
Copy
Edit
python app.py
The Flask app will start and run at http://127.0.0.1:5000/. Open this URL in your browser to access the application.

Step 5: Upload Images
On the web interface, you can upload multiple image files by clicking the "Choose Files" button.

After selecting the images, they will be displayed as thumbnails for preview.

Click on "Submit" to process the images. The text will be extracted, and PDF and PPT files will be generated for download.

Step 6: Download the Generated Files
Once the images are processed, you will be provided with download links for the generated PDF and PPT files containing the extracted text.

Project Structure
graphql
Copy
Edit
handwritten_text_converter/
├── app.py                # Flask application
├── generated_files/      # Generated PDF and PPT files are stored here
│   ├── example1.pdf      # Generated PDF example
│   ├── example1.pptx     # Generated PPT example
├── templates/            # HTML templates
│   └── index.html        # The main HTML interface for the app
└── requirements.txt      # List of Python dependencies
Troubleshooting
Issue 1: "No file selected" error
Ensure that you are uploading images using the file input field.

You can upload multiple images at once.

Issue 2: Text extraction doesn't work
Ensure that you have correctly set up the Google Cloud Vision API and configured the credentials file.

Check if the image quality is good for OCR processing.

Contributing
If you want to contribute to this project, feel free to fork the repository, create a branch, make your changes, and submit a pull request.

License
This project is open-source and available under the MIT License. See the LICENSE file for more details.

markdown
Copy
Edit

---

### Key Sections in the `README.md`:
1. **Introduction**: Describes the project and its features.
2. **Requirements**: Lists the required libraries and tools.
3. **Setup Instructions**: A step-by-step guide on how to set up the project locally.
4. **Running the Application**: Details on how to run the Flask application.
5. **Uploading Files**: Instructions on how to upload multiple images and view them.
6. **Project Structure**: Explains the directory structure of the project.
7. **Troubleshooting**: Common issues and solutions.
8. **Contributing**: How others can contribute to the project.
9. **License**: Information about the project license.

This will serve as a comprehensive guide for anyone wanting to run or contribute to the project. L