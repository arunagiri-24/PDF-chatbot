import sqlite3
from huggingface_hub import InferenceClient
from vectorSearch import vector_search


import sqlite3
import streamlit as st
from huggingface_hub import InferenceClient
from vectorSearch import vector_search
import uuid


def chat(api_key, chat_id):

    conn = sqlite3.connect("chatbot.db")
    cursor = conn.cursor()

    # -----------------------------
    # Load chat history
    # -----------------------------
    cursor.execute("""
        SELECT role, content
        FROM messages
        WHERE chat_id=?
        ORDER BY timestamp
    """, (chat_id,))

    chat_history = cursor.fetchall()

    # -----------------------------
    # Load attached documents
    # -----------------------------
    cursor.execute("""
        SELECT d.document_id, d.name
        FROM documents d
        JOIN chat_documents cd
        ON d.document_id = cd.document_id
        WHERE cd.chat_id=?
    """, (chat_id,))

    attached_docs = cursor.fetchall()
    attached_doc_ids = [doc[0] for doc in attached_docs]

    # -----------------------------
    # Load all documents
    # -----------------------------
    cursor.execute("""
        SELECT document_id, name
        FROM documents
        ORDER BY name
    """)

    all_docs = cursor.fetchall()

    st.title("💬 Chat")

    # -----------------------------
    # Document Selector
    # -----------------------------
    st.sidebar.header("Documents")

    selected_docs = st.sidebar.multiselect(
        "Documents",
        options=[doc[0] for doc in all_docs],
        default=attached_doc_ids,
        format_func=lambda x: next(
            name for doc_id, name in all_docs if doc_id == x
        )
    )

    # Update database if selection changed
    if set(selected_docs) != set(attached_doc_ids):

        cursor.execute("""
            DELETE FROM chat_documents
            WHERE chat_id=?
        """, (chat_id,))

        for doc_id in selected_docs:

            cursor.execute("""
                INSERT INTO chat_documents
                VALUES (?,?)
            """, (chat_id, doc_id))

        conn.commit()

    # -----------------------------
    # Show previous messages
    # -----------------------------
    for role, content in chat_history:

        with st.chat_message(role):
            st.markdown(content)

    # -----------------------------
    # User Input
    # -----------------------------
    query = st.chat_input("Ask a question...")

    if query:

        with st.chat_message("user"):
            st.markdown(query)

        history = ""

        for role, content in chat_history[-10:]:
            history += f"{role}: {content}\n"

        retrieved_chunks = vector_search(
            api_key,
            query=query,
            document_ids=selected_docs
        )

        prompt = f"""
Chat History:
{history}

Retrieved Context:
{retrieved_chunks}

User Question:
{query}

Answer only from the retrieved context.
"""

        client = InferenceClient(api_key=api_key)

        with st.spinner("Thinking..."):

            response = client.chat.completions.create(
                model="meta-llama/Llama-3.1-8B-Instruct",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

        reply = response.choices[0].message.content

        with st.chat_message("assistant"):
            st.markdown(reply)

        # -----------------------------
        # Save user message
        # -----------------------------
        cursor.execute("""
            INSERT INTO messages
            VALUES (?, ?, ?, ?, datetime('now'))
        """, (
            uuid.uuid4().hex,
            chat_id,
            "user",
            query
        ))

        # -----------------------------
        # Save assistant message
        # -----------------------------
        cursor.execute("""
            INSERT INTO messages
            VALUES (?, ?, ?, ?, datetime('now'))
        """, (
            uuid.uuid4().hex,
            chat_id,
            "assistant",
            reply
        ))

        conn.commit()

        st.rerun()

    conn.close()









































# def chat(api_key, chat_id):

#     conn = sqlite3.connect("chatbot.db")
#     cursor = conn.cursor()

#     # Get chat history
#     cursor.execute("""
#     SELECT role, content
#     FROM messages
#     WHERE chat_id = ?
#     ORDER BY timestamp
#     """, (chat_id,))

#     chat_history = cursor.fetchall()

#     # Get documents already attached to this chat
#     cursor.execute("""
#     SELECT d.document_id, d.name
#     FROM documents d
#     JOIN chat_documents cd
#     ON d.document_id = cd.document_id
#     WHERE cd.chat_id = ?
#     """, (chat_id,))

#     attached_docs = cursor.fetchall()

#     # Show available documents
#     cursor.execute("""
#     SELECT document_id, name
#     FROM documents
#     """)

#     all_docs = cursor.fetchall()

#     print("\nAvailable Documents:")
#     for i, (_, name) in enumerate(all_docs):
#         print(f"{i}: {name}")

#     doc_choice = input("\nEnter document numbers to use (comma separated, blank to keep current): ")

#     selected_doc_ids = [doc_id for doc_id, _ in attached_docs]

#     if doc_choice.strip():

#         indices = [int(x.strip()) for x in doc_choice.split(",")]

#         for idx in indices:
#             doc_id = all_docs[idx][0]

#             if doc_id not in selected_doc_ids:

#                 selected_doc_ids.append(doc_id)

#                 cursor.execute("""
#                 INSERT OR IGNORE INTO chat_documents
#                 (chat_id, document_id)
#                 VALUES (?, ?)
#                 """, (chat_id, doc_id))

#     conn.commit()

#     query = input("\nYou: ")

#     # Placeholder
#     retrieved_chunks = vector_search(
#         api_key,
#         query=query,
#         document_ids=selected_doc_ids
#     )

#     # Build chat context
#     context = ""

#     for role, content in chat_history[-10:]:
#         context += f"{role}: {content}\n"

#     prompt = f"""
# Chat History:
# {context}

# Retrieved Context:
# {retrieved_chunks}

# User Question:
# {query}

# Answer using the retrieved context.
# """
#     client = InferenceClient(
#         api_key=api_key
#     )
#     # print(api_key[:10])
#     # print(prompt)
#     try:
#         response = client.chat.completions.create(
#             model="meta-llama/Llama-3.1-8B-Instruct",
#             messages=[
#                 {"role": "user", "content": prompt}
#             ]
#         )
#     except Exception as e:
#         raise
    
#     reply = response.choices[0].message.content

#     print("\nAssistant:", reply)

#     # Store user message
#     cursor.execute("""
#     INSERT INTO messages
#     (message_id, chat_id, role, content, timestamp)
#     VALUES (?, ?, ?, ?, datetime('now'))
#     """, (
#         __import__("uuid").uuid4().hex,
#         chat_id,
#         "user",
#         query
#     ))

#     # Store assistant message
#     cursor.execute("""
#     INSERT INTO messages
#     (message_id, chat_id, role, content, timestamp)
#     VALUES (?, ?, ?, ?, datetime('now'))
#     """, (
#         __import__("uuid").uuid4().hex,
#         chat_id,
#         "assistant",
#         reply
#     ))

#     conn.commit()
#     conn.close()