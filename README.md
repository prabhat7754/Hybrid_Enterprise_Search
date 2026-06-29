# 🚀 Hybrid Enterprise Search

An AI-powered Enterprise Search application built using **Django**, **ChromaDB**, **BM25**, **Sentence Transformers**, **Cross-Encoder Re-ranking**, and **Ollama**.

This project allows users to upload PDF documents and ask natural language questions. It retrieves the most relevant content using a hybrid retrieval pipeline and generates accurate answers using a local Large Language Model (LLM).

---

## ✨ Features

- 📄 Upload PDF documents
- 🔍 Semantic Search using Sentence Transformers
- 📚 BM25 Keyword Search
- ⚡ Hybrid Search (Semantic + BM25)
- 🎯 Reciprocal Rank Fusion (RRF)
- 🧠 Cross-Encoder Re-ranking
- 🤖 Local LLM using Ollama (Llama 3.2)
- 💬 AI-powered Question Answering
- 📝 Chat History
- 🎨 Django Web Interface

---

## 🛠️ Tech Stack

- Python
- Django
- SQLite
- ChromaDB
- Sentence Transformers
- rank-bm25
- Ollama
- Llama 3.2
- HTML
- CSS
- JavaScript

---

## 📂 Project Structure

```
Hybrid_Enterprise_Search/
│
├── ai_engine/
├── hybrid_search/
├── search/
├── templates/
├── static/
├── media/
├── manage.py
└── requirements.txt
```

---

## 🚀 Installation

```bash
git clone https://github.com/prabhat7754/Hybrid_Enterprise_Search.git

cd Hybrid_Enterprise_Search

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

python manage.py migrate

python manage.py runserver
```

---

## 📖 How to Use

1. Start the Django server.
2. Upload a PDF document.
3. Wait until indexing is complete.
4. Ask questions related to the uploaded document.
5. Receive AI-generated answers powered by Ollama.

---

## 🎯 Future Improvements

- Multiple PDF Support
- User Authentication
- Conversation Memory
- Source Citation
- Dark Mode
- Cloud Deployment
- Streaming Responses

---

## 👨‍💻 Author

**Prabhat Singh**

GitHub:
https://github.com/prabhat7754
