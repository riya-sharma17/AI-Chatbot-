# Import PdfReader which reads PDF files
from pypdf import PdfReader


def extract_text(file_path):
    """
    Extracts all text from a PDF file
    """

    # Load the PDF file
    reader = PdfReader(file_path)

    # Variable to store extracted text
    text = ""

    # Loop through each page of the PDF
    for page in reader.pages:
        text += page.extract_text()

    # Return the full document text
    return text