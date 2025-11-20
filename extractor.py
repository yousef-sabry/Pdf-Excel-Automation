import PyPDF2

def extract_text_from_pdf(pdf_path):
    """Extract raw text from a PDF file."""
    with open(pdf_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        text = ""

        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

    return text

def extract_to_list(pdf_path):
    """Convert extracted PDF text into clean lines."""
    raw_text = extract_text_from_pdf(pdf_path)
    lines = [line.strip() for line in raw_text.split("\n") if line.strip()]
    return lines
