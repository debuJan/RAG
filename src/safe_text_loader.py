from langchain_core.documents import Document

def safe_load_text(path):
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            text = f.read()
        return [Document(page_content=text, metadata={"source": path})]
    except Exception as e:
        print("[SAFE LOADER ERROR]", e)
        return []
