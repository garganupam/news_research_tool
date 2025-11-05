<<<<<<< HEAD
#  News Research & Q&A Tool (LangChain + Streamlit)

An AI-powered research assistant that takes **news article URLs**, reads their content, and answers your questions about them using **LangChain**, **FAISS**, and **Hugging Face models**.

---

##  Features
- Extracts text automatically from any news website.
- Converts content into semantic embeddings using Sentence Transformers.
- Stores them in a FAISS vector store for fast retrieval.
- Answers user questions grounded in the article content.
- Shows the **URL source** for transparency.

---

##  Tech Stack
- **Frontend:** Streamlit  
- **LLM Framework:** LangChain  
- **Vector Store:** FAISS  
- **Embeddings:** Sentence Transformers (`all-mpnet-base-v2`)  
- **LLM:** Hugging Face Inference API


##  Installation

```bash
# 1️ Clone the repo
git clone https://github.com/<your-username>/news-research-tool.git
cd news-research-tool/resource-analyst

# 2️ Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows

# 3️ Install dependencies
pip install -r requirements.txt
=======
# news_research_tool
This project is an AI-powered news research assistant that helps users quickly analyze and query news articles using Streamlit and LangChain.
>>>>>>> 69d122d1e654f249236b04316ea58c9ff07c0ad2
