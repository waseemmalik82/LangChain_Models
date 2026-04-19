# LangChain Models 🦜🔗

A hands-on collection of LangChain implementations covering LLMs, Chat Models, and Embedding Models using various AI providers.

---

## 📁 Project Structure:
LangChain_Models/
├── 1.LLMs/
│   └── 1.llm_demo.py
├── 2.ChatModels/
│   ├── 1.chatmodel_openai.py
│   ├── chatmodel_anthropic.py
│   ├── chatmodel_gemini.py
│   ├── chatmodel_hf_api.py
│   └── chatmodel_hf_local.py
├── 3.EmbeddingModels/
│   ├── embedding_document_similarity.py
│   ├── embedding_hf_local.py
│   ├── embedding_openai_docs.py
│   └── embedding_openai_query.py
├── Langchain_Prompts/
├── requirements.txt
├── template.json
└── .env (not included - see setup)

---

## 🧠 Modules Overview

### 1. LLMs
Basic Language Model demo using LangChain and OpenAI.

### 2. Chat Models
Chat model implementations across multiple AI providers:
| File | Provider |
|---|---|
| chatmodel_openai.py | OpenAI GPT |
| chatmodel_anthropic.py | Anthropic Claude |
| chatmodel_gemini.py | Google Gemini |
| chatmodel_hf_api.py | HuggingFace API |
| chatmodel_hf_local.py | HuggingFace Local |

### 3. Embedding Models
Text embedding for similarity search and document retrieval:
| File | Description |
|---|---|
| embedding_openai_docs.py | OpenAI document embeddings |
| embedding_openai_query.py | OpenAI query embeddings |
| embedding_hf_local.py | HuggingFace local embeddings |
| embedding_document_similarity.py | Document similarity search |

---

## ⚙️ Setup & Installation

### 1. Clone the Repository
```bash
git clone https://github.com/waseemmalik82/LangChain_Models.git
cd LangChain_Models
```

### 2. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup API Keys
Create a `.env` file in the root folder:
OPENAI_API_KEY=your_openai_key
ANTHROPIC_API_KEY=your_anthropic_key
GOOGLE_API_KEY=your_gemini_key
HUGGINGFACEHUB_ACCESS_TOKEN=your_hf_token

---

## 🚀 Usage

Run any model directly from terminal:
```bash
# LLM Demo
python 1.LLMs/1.llm_demo.py

# Chat Models
python 2.ChatModels/1.chatmodel_openai.py
python 2.ChatModels/chatmodel_anthropic.py

# Embedding Models
python 3.EmbeddingModels/embedding_openai_docs.py
python 3.EmbeddingModels/embedding_document_similarity.py
```

---

## 🔑 Required API Keys

| Provider | Get API Key |
|---|---|
| OpenAI | [platform.openai.com](https://platform.openai.com) |
| Anthropic | [console.anthropic.com](https://console.anthropic.com) |
| Google Gemini | [aistudio.google.com](https://aistudio.google.com) |
| HuggingFace | [huggingface.co](https://huggingface.co/settings/tokens) |

---

## 🛡️ Important

- Never share your `.env` file
- `.env` is added to `.gitignore` for security
- Keep your API keys private at all times

---

## 👨‍💻 Author

**Waseem Malik**
GitHub: [@waseemmalik82](https://github.com/waseemmalik82)
