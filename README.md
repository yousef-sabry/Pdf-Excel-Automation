# PDF to Excel Automation Tool – Python Script

A Python automation tool that extracts text from PDF files and exports the cleaned content into a structured Excel workbook.

## Features
- Automatically detects all PDF files inside the `samples/` folder.
- Extracts raw text page-by-page.
- Cleans and organizes text into Excel sheets.
- Each PDF gets its own Excel sheet.
- Supports unlimited PDF files.

## Technologies Used
- Python
- PyPDF2
- pandas
- openpyxl

## How to Use
1. Place your PDF files inside the `samples/` folder.
2. Install dependencies:

3. Run the script:


4. The extracted Excel file will appear in:  
`output/extracted_data.xlsx`

## Project Structure
- `extractor.py` → Extracts text from PDF  
- `excel_writer.py` → Creates Excel sheets  
- `main.py` → Controls the automation workflow  
- `samples/` → Add your PDF files  
- `output/` → Generated Excel files  

## Author
Yousef Sabry

