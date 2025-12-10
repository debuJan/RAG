import os
from dotenv import load_dotenv
from src.vectorstore import FaissVectorStore
from langchain_groq import ChatGroq

load_dotenv()

class RAGSearch:
    def __init__(
        self,
        persist_dir: str = "faiss_store",
        embedding_model: str = "all-MiniLM-L6-v2",
        llm_model: str = "llama-3.1-8b-instant"
    ):
        # Load FAISS Vector Store
        self.vectorstore = FaissVectorStore(persist_dir, embedding_model)

        faiss_path = os.path.join(persist_dir, "faiss.index")
        meta_path = os.path.join(persist_dir, "metadata.pkl")

        # Build vectorstore if not exists
        if not (os.path.exists(faiss_path) and os.path.exists(meta_path)):
            from src.data_loader import load_all_documents
            docs = load_all_documents("data")
            self.vectorstore.build_from_documents(docs)
        else:
            self.vectorstore.load()

        # Load Groq API key
        groq_api_key = os.getenv("GROQ_API_KEY")
        if not groq_api_key:
            raise ValueError("❌ GROQ_API_KEY missing! Add it to your .env file.")

        # Initialize LLM
        self.llm = ChatGroq(
            groq_api_key=groq_api_key,
            model_name=llm_model,
            temperature=0.1,
            max_tokens=1024
        )
        print(f"[INFO] Groq LLM initialized: {llm_model}")

    def search_and_summarize(self, query: str, top_k: int = 5) -> str:
        results = self.vectorstore.query(query, top_k=top_k)

        # Extract text
        texts = [r.get("page_content", "") for r in results]

        # Remove duplicates
        seen = set()
        unique_texts = []
        for t in texts:
            t_clean = t.strip()
            if t_clean and t_clean not in seen:
                unique_texts.append(t_clean)
                seen.add(t_clean)

        # Build context
        context = "\n\n".join(unique_texts)

        if not context.strip():
            return "No relevant documents found in vector store."

        # Strong summarization prompt to avoid repetition
        prompt = f"""
You are an intelligence and military historian.
Using ONLY the context below, write a clean, factual, concise answer.
Avoid repetition. Merge duplicate ideas.

QUESTION:
{query}

CONTEXT:
{context}

FINAL ANSWER:
"""

        response = self.llm.invoke(prompt)
        return response.content
