import pandas as pd
import os

def save_to_excel(data_dict, output_path="output/extracted_data.xlsx"):
    """
    Save extracted PDF data to Excel file.
    Each PDF becomes a separate sheet.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        for pdf_name, lines in data_dict.items():
            df = pd.DataFrame({"Extracted Text": lines})
            sheet_name = os.path.splitext(pdf_name)[0][:31]  # Excel sheet name limit
            df.to_excel(writer, sheet_name=sheet_name, index=False)

    print(f"✔ Data saved to {output_path}")
