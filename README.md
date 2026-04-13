# 🚀 AI Knowledge Copilot (Agentic RAG & Multi-Source AI Assistant)

An intelligent AI assistant that combines Retrieval-Augmented Generation (RAG), tool-calling agents, and real-time web knowledge to deliver accurate, context-aware responses from both documents and external sources.

---------------------------------------------
## 🧠 Overview
AI Knowledge Copilot is a unified system that can:

- 📄 Answer questions from uploaded PDF documents
- 🌐 Fetch real-time information from Google Search
- 📚 Retrieve factual knowledge from Wikipedia
- 🧮 Solve mathematical expressions (calculator tool)
- 🌦️ Provide weather information
- 🐍 Execute Python-based utility tasks
- 💬 Maintain memory for multi-turn conversations



---------------------------------------------

## 🛠️ Tech Stack

- Language: Python
- Frameworks: Streamlit, LangChain, LangGraph
- LLM: Groq (LLaMA models)
- Embeddings: Google Generative AI (Gemini)
- Vector DB: FAISS
- Tools/APIs:
    - GoogleSerperAPI (Web Search)
    - Wikipedia API
    - Custom Tools (Calculator, Weather, Python execution)

---------------------------------------------
## 🏗️ System Architecture


User Query
    ↓
AI Agent (LangGraph / LangChain)
    ↓
Decision Layer (Tool Selection)
    ├── Document Retrieval (FAISS + RAG)
    ├── Google Search
    ├── Wikipedia
    ├── Calculator / Weather / Python Tool
    ↓
LLM (Groq)
    ↓
Final Response (Grounded + Context-Aware)

---------------------------------------------
## 🔥 Key Features

- ✅ Agentic AI Workflow – Dynamically selects tools based on query
- ✅ RAG Pipeline – Grounded answers from uploaded PDFs
- ✅ Multi-Source Intelligence – Combines documents + web + APIs
- ✅ Tool Integration – Search, Wikipedia, calculator, weather, Python
- ✅ Memory-enabled Conversations – Context-aware multi-turn chat
- ✅ Streaming Responses – Real-time output generation
- ✅ Hallucination Reduction – Answers based on retrieved context



---------------------------------------------

## 📂 Project Structure

AI-Knowledge-Copilot/

├── app.py                  # Main Streamlit app
├── doc_files/              # Uploaded documents
├── faiss_index/            # Vector database
├── tools/                  # Custom tools (calculator, weather, python)
├── utils/                  # Helper functions
├── requirements.txt
└── README.md  



---------------------------------------------

## ⚙️ Setup Instructions

### 1️⃣ Clone repository
```bash
git clone https://github.com/rishavkumarseth2507/AI-Knowledge-Copilot.git
cd AI-Knowledge-Copilot
```

2️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

3️⃣ Setup environment variables
```bash
GOOGLE_API_KEY=your_google_key
GROQ_API_KEY=your_groq_key
SERPER_API_KEY=your_key
OPENWEATHER_API_KEY=your_weather_key
```

4️⃣ Run the app
```bash
streamlit run app.py
```

---------------------------------------------
## 💡 Example Use Cases

- 📊 Research assistant for students and professionals
- 📄 Document-based Q&A system (PDF chatbot)
- 🤖 AI-powered knowledge assistant
- 🔍 Real-time information retrieval system
- 🧠 Intelligent multi-tool agent demo project



---------------------------------------------
👨‍💻 Author

Made with ❤️ by Rishav Kumar
M.Sc. Mathematics & Scientific Computing @ MNNIT



⭐ Support

If you like this project, give it a ⭐ on GitHub!
