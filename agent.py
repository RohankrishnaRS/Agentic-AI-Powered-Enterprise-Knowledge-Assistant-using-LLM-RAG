from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

print("🤖 Starting Agentic AI Enterprise Assistant (Offline)")

# Load embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load FAISS vector database
vectorstore = FAISS.load_local(
    "faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)

print("✅ Knowledge base loaded successfully")
print("Type 'exit' to quit\n")

def agent_reasoning(user_query: str) -> str:
    """
    Agent decides how to answer:
    Step 1: Search enterprise knowledge
    Step 2: Aggregate results
    Step 3: Return final answer
    """
    docs = vectorstore.similarity_search(user_query, k=3)

    if not docs:
        return "No relevant information found in enterprise knowledge base."

    response = ""
    for i, doc in enumerate(docs, start=1):
        response += f"{i}. {doc.page_content}\n"

    return response


while True:
    query = input("You: ")

    if query.lower() == "exit":
        print("Goodbye 👋")
        break

    print("\n🤖 Agent thinking...")
    answer = agent_reasoning(query)

    print("\n🤖 Agent Response:\n")
    print(answer)
    print("-" * 50)