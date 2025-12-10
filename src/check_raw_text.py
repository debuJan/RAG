import os

file = "data/text_files/raw_book_clean.txt"

print("Exists?", os.path.exists(file))

if not os.path.exists(file):
    exit()

with open(file, "r", encoding="utf-8") as f:
    text = f.read()

print("\nTotal characters:", len(text))
print("Total words:", len(text.split()))
print("\nPreview (first 2000 characters):\n")
print(text[:2000])
