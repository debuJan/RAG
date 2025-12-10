from src.data_loader import load_all_documents

docs = load_all_documents("data")

print("TOTAL DOCS LOADED:", len(docs))
print("\n---- DOCUMENT SOURCES ----")
seen = set()

for d in docs:
    src = d.metadata.get("source", "NO SOURCE")
    if src not in seen:
        print(src)
        seen.add(src)
