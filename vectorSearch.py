import chromadb
from huggingface_hub import InferenceClient


def vector_search(api_key,query, document_ids, top_k=5):

    # Embed query
    hf_client = InferenceClient(
        provider="hf-inference",
        api_key=api_key
    )

    query_embedding = hf_client.feature_extraction(
        text=query,
        model="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Connect to ChromaDB
    chroma_client = chromadb.PersistentClient(path="./chroma_db")

    collection = chroma_client.get_collection(
        name="document_chunks"
    )

    # Search only selected documents
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
        where={
            "document_id": {
                "$in": document_ids
            }
        }
    )

    chunks = results["documents"][0]

    return "\n\n".join(chunks)