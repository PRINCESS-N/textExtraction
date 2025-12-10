# Text Detection and OCR Application

A Python-based GUI application that performs Optical Character Recognition (OCR) on images or live camera feed using OpenCV, PyTesseract, and PyQt5.

## Features

- Load and display images
- Real-time text detection with bounding boxes
- Extract text from selected regions of interest (ROI)
- Live camera feed support
- Simple and intuitive user interface

## Requirements

- Python 3.7+
- Tesseract OCR engine
- Required Python packages (see Installation)

## Installation

1. **Install Tesseract OCR**
   - On Ubuntu/Debian:
     ```bash
     sudo apt update
     sudo apt install tesseract-ocr
     ```
   - On Windows:
     - Download and install Tesseract from [UB Mannheim's repository](https://github.com/UB-Mannheim/tesseract/wiki)
     - Add Tesseract to your system PATH

2. **Set up Python environment**
   ```bash
   # Create and activate a virtual environment (recommended)
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate

   # Install required packages
   pip install opencv-python pytesseract PyQt5
   ```

## Usage

1. Run the application:
   ```bash
   python textDetect.py
   ```

2. Use the interface to:
   - Click "Load Image" to select an image file
   - Click and drag to select a region of interest (ROI)
   - Click "Run OCR" to detect and extract text
   - Click "Open Camera" to use your webcam

## Troubleshooting

- If you encounter issues with Tesseract path, modify line 11 in `textDetect.py` to point to your Tesseract installation.
- Ensure all required dependencies are installed.
- On Linux, you might need to install additional Tesseract language packs if needed.

## License

This project is open source and available under the MIT License.

## Acknowledgments

- [OpenCV](https://opencv.org/) for computer vision capabilities
- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) for text recognition
- [PyQt5](https://www.riverbankcomputing.com/software/pyqt/) for the GUI framework
