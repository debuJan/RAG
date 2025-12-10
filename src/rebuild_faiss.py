from src.data_loader import load_all_documents
from src.vectorstore import FaissVectorStore

# FORCE REBUILD FAISS
docs = load_all_documents("data")
store = FaissVectorStore("faiss_store", "all-MiniLM-L6-v2")

# Build new FAISS index
store.build_from_documents(docs)

print("\n[✔] FAISS rebuilt successfully with", len(docs), "documents!")
