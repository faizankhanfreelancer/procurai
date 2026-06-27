# 🚀 ProcurAI

> **An AI-Powered Procurement Intelligence Platform built with Generative AI, Agentic AI, and Retrieval-Augmented Generation (RAG).**

![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Latest-green)
![React](https://img.shields.io/badge/React-19-blue)
![Docker](https://img.shields.io/badge/Docker-Enabled-blue)
![OpenAI](https://img.shields.io/badge/OpenAI-API-black)
![License](https://img.shields.io/badge/License-MIT-green)

---

# 📖 Overview

Traditional procurement systems often require users to manually search through large volumes of supplier documents, procurement policies, contracts, and internal knowledge bases. This process is time-consuming and frequently results in inefficient decision-making.

**ProcurAI** is an AI-powered procurement platform that combines **Large Language Models (LLMs)**, **Retrieval-Augmented Generation (RAG)**, and **Agentic AI** to deliver intelligent, context-aware procurement assistance.

Rather than acting as a simple chatbot, ProcurAI retrieves relevant procurement knowledge, reasons over the retrieved information, and generates accurate, context-aware responses that help users make better procurement decisions.

The project demonstrates how modern AI frameworks can be integrated into a production-style full-stack application.

---

# 🎯 Objectives

The primary objectives of ProcurAI are:

- Automate procurement-related question answering
- Improve procurement decision support
- Enable semantic search over procurement documents
- Reduce manual document lookup
- Demonstrate production-ready AI architecture
- Showcase modern AI engineering practices

---

# ✨ Features

## 🤖 AI Procurement Assistant

- Natural language conversations
- Procurement knowledge retrieval
- Context-aware responses
- Intelligent document understanding

---

## 🧠 Retrieval-Augmented Generation (RAG)

- Document indexing
- Vector embeddings
- Semantic similarity search
- Knowledge-grounded responses

---

## ⚡ Agentic AI

- Multi-step reasoning
- Intelligent workflow orchestration
- LangGraph state management
- Tool execution

---

## 🔐 Authentication

- JWT Authentication
- Secure APIs
- User session management

---

## 📊 Database

- PostgreSQL
- SQLAlchemy ORM
- Database migrations
- Persistent storage

---

## ⚡ Performance

- Redis caching
- Optimized API responses
- Fast retrieval

---

## 🌐 Modern Frontend

- React
- Vite
- Responsive UI
- Component-based architecture

---

# 🏗 System Architecture

```
                    User
                      │
                      ▼
            React + Vite Frontend
                      │
                      ▼
                 FastAPI API
                      │
        ┌─────────────┼─────────────┐
        │             │             │
        ▼             ▼             ▼
 PostgreSQL       Redis Cache     JWT Auth
        │
        ▼
     LangChain
        │
        ▼
     LangGraph
        │
        ▼
     RAG Pipeline
        │
        ▼
     FAISS Vector DB
        │
        ▼
      OpenAI GPT
        │
        ▼
 Intelligent Procurement Response
```

---

# 🧠 AI Workflow

```
User Query
      │
      ▼
React Frontend
      │
      ▼
FastAPI Backend
      │
      ▼
LangGraph Agent
      │
      ▼
LangChain
      │
      ▼
Generate Embedding
      │
      ▼
FAISS Search
      │
      ▼
Retrieve Relevant Documents
      │
      ▼
Build Context
      │
      ▼
OpenAI LLM
      │
      ▼
Generate Response
      │
      ▼
Return Answer
```

---

# 🛠 Technology Stack

## Artificial Intelligence

- OpenAI API
- LangChain
- LangGraph
- Retrieval-Augmented Generation (RAG)
- FAISS
- Prompt Engineering

---

## Backend

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Redis
- JWT Authentication

---

## Frontend

- React.js
- Vite
- JavaScript
- HTML5
- CSS3

---

## DevOps

- Docker
- Docker Compose
- Git
- GitHub

---

# 📂 Project Structure

```
procurai/

backend/
│
├── app/
│   ├── api/
│   ├── agents/
│   ├── models/
│   ├── schemas/
│   ├── services/
│   ├── database/
│   ├── rag/
│   ├── utils/
│   └── main.py
│
frontend/
│
├── src/
│   ├── components/
│   ├── pages/
│   ├── services/
│   ├── store/
│   └── App.jsx
│
docker-compose.yml
README.md
.env.example
```

---

# ⚙ Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/procurai.git

cd procurai
```

---

## Backend

```bash
cd backend

python -m venv venv

source venv/bin/activate

pip install -r requirements.txt
```

Windows

```bash
venv\Scripts\activate
```

---

## Frontend

```bash
cd frontend

npm install
```

---

## Environment Variables

Create a `.env` file.

```env
OPENAI_API_KEY=

DATABASE_URL=

REDIS_URL=

JWT_SECRET=

SECRET_KEY=
```

---

## Run with Docker

```bash
docker compose up --build
```

---

## Run Backend

```bash
uvicorn app.main:app --reload
```

---

## Run Frontend

```bash
npm run dev
```

---

# 📷 Screenshots

Add screenshots here.

```
Home Page

Chat Interface

Dashboard

Login

Procurement Assistant
```

---

# 🚀 Future Enhancements

- Multi-Agent AI
- Vendor Recommendation Engine
- PDF Understanding
- OCR Integration
- Document Upload
- Contract Risk Analysis
- Procurement Analytics
- Cloud Deployment
- Kubernetes
- CI/CD Pipeline
- Monitoring & Logging

---

# 📚 What I Learned

This project significantly strengthened my understanding of:

- AI System Design
- Production AI Architecture
- Large Language Models (LLMs)
- Agentic AI
- Retrieval-Augmented Generation
- LangChain
- LangGraph
- FastAPI
- PostgreSQL
- Redis
- Docker
- Full-Stack AI Development
- API Design
- Authentication
- Debugging Distributed Systems

---

# 🤝 Contributing

Contributions are welcome.

If you'd like to improve ProcurAI:

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push your branch
5. Open a Pull Request

---

# 📄 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

## Faizan Khan

**AI Engineer | Machine Learning Engineer | Generative AI Developer**

- LinkedIn: https://linkedin.com/in/yourprofile
- GitHub: https://github.com/yourusername
- Email: your@email.com

---

⭐ If you found this project helpful, consider giving it a **Star**.
