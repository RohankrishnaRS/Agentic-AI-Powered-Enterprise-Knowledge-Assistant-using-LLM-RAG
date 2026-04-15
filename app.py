from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

print("✅ Starting Enterprise Knowledge Assistant (Offline RAG Mode)")

# Load embeddings (same model used during ingest)
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load FAISS vector store
vectorstore = FAISS.load_local(
    "faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)

print("✅ Knowledge base loaded successfully")
print("Type 'exit' to quit\n")

while True:
    query = input("You: ")

    if query.lower() == "exit":
        print("Goodbye 👋")
        break

    docs = vectorstore.similarity_search(query, k=2)

    print("\n📄 Retrieved Knowledge:\n")
    for i, doc in enumerate(docs, start=1):
        print(f"{i}. {doc.page_content}\n")

    print("-" * 50)