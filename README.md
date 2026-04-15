# Agentic AI – Enterprise Knowledge Assistant (Offline)

## 📌 Overview
This project is an **offline Agentic AI system** designed for enterprise environments.  
It performs **knowledge retrieval, reasoning, and response aggregation** using FAISS and HuggingFace embeddings — without internet or paid LLM APIs.

## 🧠 Key Features
- ✅ Agentic reasoning pipeline
- ✅ Retrieval-Augmented Generation (RAG)
- ✅ Offline FAISS vector database
- ✅ No OpenAI / Internet dependency
- ✅ Enterprise-safe architecture

## 🏗️ Architecture
1. Documents ingested via `ingest.py`
2. Embedded using HuggingFace sentence-transformers
3. Stored in FAISS vector store
4. Agent logic searches + aggregates knowledge
5. Response returned to user

## 📁 Folder Structure
