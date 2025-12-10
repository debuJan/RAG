from src.search import RAGSearch

# Example usage
if __name__ == "__main__":
    rag = RAGSearch()

    query = "What are common applications of machine learning?"
    summary = rag.search_and_summarize(query, top_k=3)

    print("\n=== SUMMARY ===\n")
    print(summary)
