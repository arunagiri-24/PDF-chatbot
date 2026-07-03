\# 📄 RAG PDF Chatbot



A Retrieval-Augmented Generation (RAG) chatbot that allows users to upload one or more PDF documents and have natural conversations grounded in the document content. The application features persistent document storage, multi-document chat sessions, conversation history, and an intuitive Streamlit interface.



\---



**Important Note: Make sure to enter your API key in .env file** 







\## ✨ Features



\### 📚 Document Library

\- Upload PDF documents through the UI.

\- Automatic text extraction using PyMuPDF.

\- Recursive text chunking.

\- Vector embedding generation using Hugging Face Inference API.

\- Persistent storage of embeddings in ChromaDB.

\- Document metadata stored in SQLite.

\- View all uploaded documents.



\### 💬 Chat System

\- Create new chat sessions.

\- Resume previous conversations.

\- Rename chat titles.

\- Persistent chat history.

\- Multi-turn conversation memory.

\- Chat history included in every LLM prompt.



\### 📄 Multi-Document RAG

\- Attach one or more documents to a chat.

\- Retrieve only relevant chunks from the selected documents.

\- Continue conversations while changing document selections.



\### 🧠 Retrieval-Augmented Generation

\- Semantic vector search using ChromaDB.

\- Relevant chunk retrieval.

\- Context-aware response generation using Llama 3.1.

\- Previous conversation history supplied as context.



\### 💾 Persistent Storage

\- SQLite database for:

&#x20; - Documents

&#x20; - Chats

&#x20; - Messages

&#x20; - Chat-Document relationships

\- ChromaDB for vector embeddings.



\---



\# Tech Stack



| Component | Technology |

|----------|------------|

| Frontend | Streamlit |

| Language | Python |

| Database | SQLite |

| Vector Database | ChromaDB |

| PDF Parsing | PyMuPDF |

| Text Chunking | LangChain |

| Embeddings | sentence-transformers/all-MiniLM-L6-v2 |

| LLM | Meta Llama 3.1 8B Instruct |

| API | Hugging Face Inference API |



\---



\# Project Structure



```

RAG-PDF-Chatbot/

│

├── main.py

├── chat.py

├── chatCreation.py

├── documentLibrary.py

├── vectorSearch.py

├── database.py

├── config.py

│

├── chatbot.db

├── chroma\_db/

├── uploads/

│

├── requirements.txt

├── .env

└── README.md

```



\---



\# Database Schema



\## Documents



Stores uploaded document metadata.



| Column | Type |

|---------|------|

| document\_id | TEXT |

| name | TEXT |

| upload\_date | TEXT |

| status | TEXT |



\---



\## Chats



Stores chat metadata.



| Column | Type |

|---------|------|

| chat\_id | TEXT |

| title | TEXT |

| created\_at | TEXT |



\---



\## Messages



Stores conversation history.



| Column | Type |

|---------|------|

| message\_id | TEXT |

| chat\_id | TEXT |

| role | TEXT |

| content | TEXT |

| timestamp | TEXT |



\---



\## Chat Documents



Many-to-many relationship between chats and documents.



| Column | Type |

|---------|------|

| chat\_id | TEXT |

| document\_id | TEXT |



\---



\# RAG Pipeline



```

Upload PDF

&#x20;     │

&#x20;     ▼

Extract Text (PyMuPDF)

&#x20;     │

&#x20;     ▼

Chunk Text

&#x20;     │

&#x20;     ▼

Generate Embeddings

&#x20;     │

&#x20;     ▼

Store in ChromaDB

&#x20;     │

&#x20;     ▼

Save Metadata in SQLite

```



During chat:



```

User Query

&#x20;     │

&#x20;     ▼

Retrieve Chat History

&#x20;     │

&#x20;     ▼

Retrieve Selected Documents

&#x20;     │

&#x20;     ▼

Semantic Vector Search

&#x20;     │

&#x20;     ▼

Build Prompt

&#x20;     │

&#x20;     ▼

Llama 3.1

&#x20;     │

&#x20;     ▼

Store Conversation

&#x20;     │

&#x20;     ▼

Display Response

```



\---



\# Installation



Clone the repository



```bash

git clone https://github.com/yourusername/RAG-PDF-Chatbot.git



cd RAG-PDF-Chatbot

```



Create a virtual environment



```bash

python -m venv venv

```



Activate it



Windows



```bash

venv\\Scripts\\activate

```



Linux / macOS



```bash

source venv/bin/activate

```



Install dependencies



```bash

pip install -r requirements.txt

```



\---



\# Environment Variables



Create a `.env` file.



```env

HF\_API\_KEY=your\_huggingface\_api\_key

DATABASE\_PATH=chatbot.db

CHROMA\_DB\_PATH=chroma\_db

```



\---



\# Running the Application



```bash

streamlit run main.py

```



\---



\# Screens



\- Home Page

\- Create New Chat

\- Previous Chats

\- Document Library

\- Chat Interface



\---



\# Current Features



\- PDF Upload

\- Automatic Chunking

\- Embedding Generation

\- ChromaDB Integration

\- SQLite Persistence

\- Multi-document Chat

\- Previous Chat History

\- Rename Chats

\- Resume Conversations

\- Chat History Context

\- Retrieval-Augmented Generation



\---



\# Future Improvements



\- Automatic chat title generation using the LLM

\- Streaming responses

\- Source citations for retrieved chunks

\- OCR support for scanned PDFs

\- Hybrid (BM25 + Vector) retrieval

\- Conversation summarization for long chats

\- Delete individual documents/chats

\- Authentication and multi-user support

\- Docker deployment

\- PostgreSQL support

\- REST API



\---



\# Learning Outcomes



This project demonstrates practical implementation of:



\- Retrieval-Augmented Generation (RAG)

\- Vector Databases

\- Semantic Search

\- Prompt Engineering

\- LLM Integration

\- Document Processing

\- Streamlit Application Development

\- SQLite Database Design

\- ChromaDB

\- LangChain Text Splitters

\- Hugging Face Inference API



\---



\# Author



\*\*Arun A\*\*



Computer Science Undergraduate



Interested in AI, Machine Learning, LLMs, and Retrieval-Augmented Generation systems.



\---



\## License



This project is licensed under the MIT License.

