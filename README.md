# Handwritten Text Recognition

A web application that extracts handwritten text from uploaded images using EasyOCR and displays both the original OCR output and spell-corrected text.

## Features

- Upload handwritten images in PNG, JPG, and JPEG formats.
- Display the uploaded image.
- Extract text using EasyOCR.
- Display raw OCR results.
- Show spell-corrected text using TextBlob.
- Display confidence scores for detected text.

## Technologies Used

- Python
- Streamlit
- EasyOCR
- PyTorch
- Pillow
- NumPy
- TextBlob

## Installation and Setup

1. Clone this repository:
   git clone https://github.com/Mallikakudumula/Hand-Written-recognization.git

2. Open the project folder.

3. Install the required dependencies:
   pip install -r requirements.txt

4. Run the application:
   streamlit run app.py

## How It Works

1. Upload a handwritten image.
2. EasyOCR detects and extracts text.
3. TextBlob attempts to correct spelling.
4. View the original and corrected text along with confidence scores.

## Project Purpose

This project demonstrates handwritten text extraction through a simple web interface using a pretrained OCR engine.
