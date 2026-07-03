import chromadb
import uuid
from langchain_text_splitters import RecursiveCharacterTextSplitter
from huggingface_hub import InferenceClient
from datetime import datetime
import sqlite3

def store_document(text, document_name,api_key):
    
    # Generate document ID
    document_id = str(uuid.uuid4())

    # Chunking
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )
    chunks = splitter.split_text(text)

    # HF Client
    hf_client = InferenceClient(
        provider="hf-inference",
        api_key=api_key
    )

    # ChromaDB
    chroma_client = chromadb.PersistentClient(path="./chroma_db")
    collection = chroma_client.get_or_create_collection(
        name="document_chunks"
    )

    # Store chunks
    for i, chunk in enumerate(chunks):

        embedding = hf_client.feature_extraction(
            text=chunk,
            model="sentence-transformers/all-MiniLM-L6-v2"
        )

        collection.add(
            ids=[str(uuid.uuid4())],
            embeddings=[embedding],
            documents=[chunk],
            metadatas=[{
                "document_id": document_id,
                "document_name": document_name,
                "chunk_index": i
            }]
        )


    conn = sqlite3.connect("chatbot.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO documents
    (document_id, name, upload_date, status)
    VALUES (?, ?, ?, ?)
    """, (
        document_id,
        document_name,
        datetime.now().isoformat(),
        "processed"
    ))

    conn.commit()
    conn.close()
    return document_id