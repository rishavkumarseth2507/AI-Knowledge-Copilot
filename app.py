# ---------------- ENV SETUP ----------------
from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import shutil
import uuid

# ---------------- LANGCHAIN IMPORTS ----------------
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_groq import ChatGroq
from langchain_community.vectorstores import FAISS

from langchain.tools import tool
from langchain_community.utilities import GoogleSerperAPIWrapper, WikipediaAPIWrapper
from langchain_community.tools import WikipediaQueryRun, Tool

from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver

# ---------------- SESSION STATE ----------------
if "agent" not in st.session_state:
    st.session_state.agent = None

if "messages" not in st.session_state:
    st.session_state.messages = []

if "vector_db" not in st.session_state:
    st.session_state.vector_db = None


# ---------------- UI ----------------
st.set_page_config(page_title="AI Knowledge Copilot", layout="wide")
st.title("🧠 AI Knowledge Copilot")
st.markdown("Docs + Web + Agentic AI 🔥")


# ---------------- SIDEBAR ----------------
mode = st.sidebar.selectbox(
    "Mode",
    ["Auto", "Document Only", "Web Only"]
)

if st.sidebar.button("🧹 Clear Chat"):
    st.session_state.messages = []

# ---------------- CLEAN OLD DATA ----------------
def clean_old_data():
    if os.path.exists("./doc_files/"):
        shutil.rmtree("./doc_files/")
    if os.path.exists("faiss_index"):
        shutil.rmtree("faiss_index")


# ---------------- DOCUMENT PROCESSING ----------------
def process_documents(path):
    loader = PyPDFDirectoryLoader(path)
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    docs = splitter.split_documents(docs)

    emb = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")

    vector_db = FAISS.from_documents(docs, emb)
    vector_db.save_local("faiss_index")

    st.session_state.vector_db = vector_db


# ---------------- TOOLS ----------------
search = GoogleSerperAPIWrapper()
def google_search_func(__arg1: str) -> str:
    return search.run(__arg1)

search_tool = Tool(
    name="google_search",
    description="Use this for latest or real-time information",
    func=google_search_func
)

"""
wiki_runner = WikipediaQueryRun(
    api_wrapper=WikipediaAPIWrapper()
)

def wikipedia_search(__arg1: str) -> str:
    return wiki_runner.run(__arg1)

wiki_tool = Tool(
    name="wikipedia",
    description="Use this for general knowledge queries",
    func=wikipedia_search
)
"""




def retrieve_context_func(__arg1: str) -> str:
    query = __arg1

    vector_db = st.session_state.get("vector_db", None)

    if vector_db is None:
        if not os.path.exists("faiss_index"):
            return "No documents uploaded."

        emb = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")
        vector_db = FAISS.load_local(
            "faiss_index",
            emb,
            allow_dangerous_deserialization=True
        )
        st.session_state.vector_db = vector_db

    docs = vector_db.similarity_search(query=query, k=5)

    if not docs:
        return "No relevant context found."

    context = ""
    for doc in docs:
        page = doc.metadata.get("page", "unknown")
        context += f"[Page {page + 1}] {doc.page_content}\n\n"

    return context

retrieve_context = Tool(
    name="retrieve_context",
    description="Retrieve relevant context from uploaded PDF documents",
    func=retrieve_context_func
)


# ---------------- AGENT CREATION ----------------
def create_agent_with_mode(mode):

    llm = ChatGroq(model="llama-3.3-70b-versatile", streaming=False)

    if mode == "Document Only":
        tools = [retrieve_context]

        prompt = """
                    You are a Document AI assistant.

                    Rules:
                    - ONLY use retrieve_context
                    - Answer strictly from documents
                    - If not found, say "Not found in document"
                """

    elif mode == "Web Only":
        tools = [search_tool]

        prompt = """
                    You are a Web Research AI.

                    Rules:
                    - Use google_search for latest info
                    - Use wikipedia for general knowledge
                    - Always provide accurate answers
                """

    else:  # AUTO MODE 🔥
        tools = [retrieve_context, search_tool]

        prompt = """
You are an AI Knowledge Copilot.

You MUST follow these rules STRICTLY:

1. If ANY document is uploaded:
   - ALWAYS prefer using retrieve_context
   - Even for general queries like "projects", "skills", etc.

2. If no relevant context found:
   - Then answer normally

3. If question is about recent/current info:
   → use google_search

IMPORTANT:
- Use ONLY ONE tool at a time
- Do NOT ignore documents if available
"""
    memory = MemorySaver()

    agent = create_react_agent(
        model=llm,
        tools=tools,
        prompt=prompt,
        checkpointer=memory
    )

    return agent


# ---------------- FILE UPLOAD ----------------
st.markdown("### 📂 Upload Documents (Optional)")
uploaded = st.file_uploader(
    "",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded:
    with st.spinner("Processing documents..."):
        clean_old_data()

        path = "./doc_files/"
        os.makedirs(path, exist_ok=True)

        for file in uploaded:
            with open(os.path.join(path, file.name), "wb") as f:
                f.write(file.getvalue())

        process_documents(path)
        st.success("Documents processed ✅")
else:
    st.session_state.vector_db = None
    if os.path.exists("faiss_index"):
        shutil.rmtree("faiss_index")
    if os.path.exists("./doc_files/"):
        shutil.rmtree("./doc_files/")

# ---------------- INIT AGENT ----------------
if "current_mode" not in st.session_state:
    st.session_state.current_mode = mode

if (
    st.session_state.agent is None 
    or st.session_state.current_mode != mode
):
    st.session_state.agent = create_agent_with_mode(mode)
    st.session_state.current_mode = mode


# ---------------- CHAT UI ----------------
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).markdown(msg["content"])




query = st.chat_input("Ask anything...")

if query:
    st.session_state.messages.append({"role": "user", "content": query})
    st.chat_message("user").markdown(query)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            vector_db = st.session_state.get("vector_db", None)

            if vector_db is not None and mode != "Web Only":
                docs = vector_db.similarity_search(query=query, k=5)

                if docs:
                    context = ""
                    for doc in docs:
                        page = doc.metadata.get("page", "unknown")
                        context += f"[Page {page + 1}] {doc.page_content}\n\n"

                    prompt = f"""
Answer the question using ONLY the context below:

{context}

Question: {query}
"""
                    llm = ChatGroq(model="llama-3.3-70b-versatile", streaming=False)
                    final_answer = llm.invoke(prompt).content
                else:
                    final_answer = "No relevant info found in document."

            else:
                response = st.session_state.agent.invoke(
                    {"messages": [("user", query)]},
                    {"configurable": {"thread_id": "copilot"}}
                )
                final_answer = response["messages"][-1].content

            st.markdown(final_answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": final_answer}
    )