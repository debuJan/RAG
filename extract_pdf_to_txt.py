from pypdf import PdfReader
import os

# TODO: UPDATE THIS PATH TO YOUR PDF IN GOOGLE DRIVE SYNCED FOLDER
pdf_path = "G:\My Drive\RAW A History of Indias Covert Operations by Yatish Yadav (z-lib.org).pdf"

# Output file inside your project
output_file = "data/text_files/raw_book_clean.txt"

# Ensure output folder exists
os.makedirs("data/text_files", exist_ok=True)

reader = PdfReader(pdf_path)
print("Total pages:", len(reader.pages))

full_text = []

for i, page in enumerate(reader.pages):
    text = page.extract_text()
    if text:
        full_text.append(text)
    print(f"Extracted page {i+1}")

# Save entire extracted text
with open(output_file, "w", encoding="utf-8") as f:
    f.write("\n\n".join(full_text))

print("Extraction complete. Saved to:", output_file)
