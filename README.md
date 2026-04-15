# Agentic AI Powered Enterprise Knowledge Assistant
**(LLM + RAG Based Architecture)**

---

## 📌 Project Overview

This project implements an **Agentic AI-powered enterprise knowledge assistant** using **Retrieval-Augmented Generation (RAG)** principles.  
It enables users to query internal enterprise documents and receive **accurate, context-aware answers** by combining semantic search with agentic reasoning.

The system is designed to be **enterprise-safe**, modular, and extensible, and it supports **offline execution** for restricted environments.

---

## 🧠 Core Concepts

- Agentic AI (reasoning-driven orchestration)
- Retrieval-Augmented Generation (RAG)
- Vector embeddings and semantic search
- FAISS vector database
- Environment-based configuration
- LLM-ready scalable architecture

---

## ✨ Features

- Enterprise document ingestion
- Semantic similarity search using embeddings
- Agent-style reasoning pipeline
- Offline execution support
- Secure handling of environment variables
- Modular and extensible design

---

## 🏗️ System Architecture
User Query
↓
Agent Reasoning Logic
↓
FAISS Vector Search
↓
Relevant Knowledge Retrieval
↓
Answer Aggregation
↓
Final Response

---

## 📁 Project Structure


Agentic-AI-Powered-Enterprise-Knowledge-Assistant/
│
├── agent.py           # Agentic reasoning and response logic
├── ingest.py          # Document ingestion and vector creation
├── app.py             # Simple chat interface
├── data/              # Enterprise knowledge documents
├── faiss_index/       # Vector store (auto-generated)
├── requirements.txt   # Python dependencies
├── .env.example       # Environment variable template
├── .gitignore
└── README.md

---

## ⚙️ Setup and Installation

### 1️⃣ Clone the Repository

git clone https://github.com/<your-username>/Agentic-AI-Powered-Enterprise-Knowledge-Assistant.git
cd Agentic-AI-Powered-Enterprise-Knowledge-Assistant</your-username>

---

### 2️⃣ Create and Activate Virtual Environment

python -m venv venv
venv\Scripts\activate

---

### 3️⃣ Install Dependencies

pip install -r requirements.txt

---

### 4️⃣ Environment Configuration

Create a `.env` file in the project root using the template below:


OPENAI_API_KEY=
AZURE_OPENAI_ENDPOINT=
AZURE_OPENAI_DEPLOYMENT_NAME=

**Note:**  
The `.env` file is excluded from version control for security purposes.  
Only `.env.example` is committed to the repository.

---

### 5️⃣ Ingest Enterprise Knowledge (Run Once)

python ingest.py

This step:
- Reads documents from the `data/` directory
- Generates vector embeddings
- Stores them in a FAISS index

---

### 6️⃣ Run the Agentic AI Assistant

python agent.py

---

## 🧪 Sample Interaction


You: explain leave policy
Agent Response:
Employees are entitled to 20 days of annual leave per year.

---

## 🔐 Security Practices

- Sensitive data managed via environment variables
- `.env` excluded using `.gitignore`
- No secrets committed to source control
- Suitable for enterprise and academic environments

---

## 🎯 Use Cases

- Enterprise policy assistant
- Internal document search
- HR / IT knowledge base
- Offline AI assistant
- Final-year academic AI project

---

## 🧠 Why This Is Agentic AI

The system demonstrates agentic behavior by autonomously retrieving relevant knowledge using vector search, reasoning over retrieved content, and generating structured responses using a modular pipeline.

---

## 🚀 Future Enhancements

- Integration with Azure OpenAI or OpenAI LLMs
- Multi-agent collaboration
- Web-based UI (Streamlit / React)
- Role-based document access
- Persistent database storage

---

## 👨‍💻 Author

Rohan Krishna R S  
Associate Software Engineer  
Chennai, India

---

## ⭐ Support

If you find this project useful, consider starring the repository on GitHub.
