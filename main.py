import os
from extractor import extract_to_list
from excel_writer import save_to_excel

PDF_FOLDER = "samples/"

def process_pdfs():
    if not os.path.exists(PDF_FOLDER):
        print("❌ 'samples' folder not found. Please add your PDF files there.")
        return

    pdf_files = [f for f in os.listdir(PDF_FOLDER) if f.lower().endswith(".pdf")]

    if not pdf_files:
        print("❌ No PDF files found in 'samples/'. Add some PDFs and try again.")
        return

    extracted_data = {}

    for pdf in pdf_files:
        path = os.path.join(PDF_FOLDER, pdf)
        print(f"🔍 Extracting: {pdf}")
        lines = extract_to_list(path)
        extracted_data[pdf] = lines

    save_to_excel(extracted_data)

if __name__ == "__main__":
    process_pdfs()
