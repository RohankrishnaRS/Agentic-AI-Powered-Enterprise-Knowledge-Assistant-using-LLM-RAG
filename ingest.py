from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from dotenv import load_dotenv

# Load API key
load_dotenv()

# Load TXT document
loader = TextLoader("data/company_policy.txt", encoding="utf-8")
documents = loader.load()
print("Documents loaded:", len(documents))

# Split into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
chunks = text_splitter.split_documents(documents)
print("Chunks created:", len(chunks))

# Create embeddings
embeddings = OpenAIEmbeddings()

# Store in FAISS
vectorstore = FAISS.from_documents(chunks, embeddings)
vectorstore.save_local("faiss_index")

print("✅ TXT indexed successfully (RAG ready)")
