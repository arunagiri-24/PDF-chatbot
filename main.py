from dotenv import load_dotenv
load_dotenv()
import os
import sqlite3
api_key = os.getenv("API_KEY")
# print(api_key)

from DB_setup import initialSetup
#initialSetup()

from docPreprocess import preprocess

# txt=preprocess()0
# print(txt[:100])

from embedding import store_document

# doc_id = store_document(txt,"document 1",api_key)
# print(doc_id)

from chatCreation import create_chat
# chat_id = create_chat('first chat')

from chat import chat
# chat(api_key,chat_id)

import streamlit as st


import sqlite3

def rename_chat(chat_id, new_title):

    conn = sqlite3.connect("chatbot.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE chats
        SET title = ?
        WHERE chat_id = ?
    """, (new_title, chat_id))

    conn.commit()
    conn.close()



def get_all_chats():

    conn = sqlite3.connect("chatbot.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            c.chat_id,
            c.title,
            c.created_at,
            (
                SELECT content
                FROM messages m
                WHERE m.chat_id = c.chat_id
                ORDER BY timestamp DESC
                LIMIT 1
            ) AS last_message
        FROM chats c
        ORDER BY c.created_at DESC
    """)

    chats = cursor.fetchall()

    conn.close()

    return chats

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="RAG Document Assistant",
    page_icon="📄",
    layout="wide"
)

# ----------------------------
# Session State
# ----------------------------
if "page" not in st.session_state:
    st.session_state.page = "home"


# ----------------------------
# Navigation Functions
# ----------------------------
def go_to_new_chat():
    st.session_state.page = "new_chat"


def go_to_previous_chats():
    st.session_state.page = "previous_chats"


def go_to_document_library():
    st.session_state.page = "document_library"


def go_home():
    st.session_state.page = "home"
    st.session_state.chat_id = None
    st.rerun()

def go_to_chat(chat_id):
    st.session_state.chat_id = chat_id
    st.session_state.page = "chat"

# ----------------------------
# HOME PAGE
# ----------------------------
if st.session_state.page == "home":

    st.markdown(
        """
        <h1 style='text-align:center;'> PDF Chatbot</h1>
        <h4 style='text-align:center;color:gray;'>
        Chat with one or multiple PDF documents
        </h4>
        """,
        unsafe_allow_html=True
    )

    st.write("")
    st.write("")
    st.write("")

    c1, c2, c3 = st.columns([1, 2, 1])

    with c2:

        if st.button(
            "+ Create New Chat",
            use_container_width=True,
            type="primary"
        ):
            go_to_new_chat()

        st.write("")

        if st.button(
            "💬 Previous Chats",
            use_container_width=True
        ):
            go_to_previous_chats()

        st.write("")

        if st.button(
            "📚 Document Library",
            use_container_width=True
        ):
            go_to_document_library()



# ----------------------------
# NEW CHAT PAGE
# ----------------------------

elif st.session_state.page == "new_chat":

    st.title("+ Create New Chat")

    if "chat_id" not in st.session_state:
        st.session_state.chat_id = None

    if st.session_state.chat_id is None:
        st.session_state.chat_id = create_chat("New Chat")

    chat(api_key, st.session_state.chat_id)
    

    with st.sidebar:
        st.title("Navigation")

        if st.button("Home", use_container_width=True):
            go_home()
    

#-----------------------------------------

elif st.session_state.page == "chat":

    if st.session_state.chat_id is None:
        st.error("No chat selected.")
        st.stop()

    chat(api_key, st.session_state.chat_id)
    with st.sidebar:
        st.title("Navigation")

        if st.button("Home", use_container_width=True):
            go_home()





# ----------------------------
# PREVIOUS CHATS PAGE
# ----------------------------

elif st.session_state.page == "previous_chats":

    for chat_id, title, created_at, last_message  in get_all_chats():

        with st.container(border=True):

            col1, col2 = st.columns([5, 1])

            with col1:
                st.subheader(title)
                st.caption(created_at)

            with col2:
                if st.button("✏️", key=f"edit_{chat_id}"):
                    st.session_state.edit_chat = chat_id
                    st.rerun()

            if st.session_state.get("edit_chat") == chat_id:

                new_title = st.text_input(
                    "New chat title",
                    value=title,
                    key=f"title_{chat_id}"
                )

                c1, c2 = st.columns(2)

                with c1:
                    if st.button("Save", key=f"save_{chat_id}"):

                        rename_chat(chat_id, new_title)

                        st.session_state.edit_chat = None
                        st.rerun()

                with c2:
                    if st.button("Cancel", key=f"cancel_{chat_id}"):

                        st.session_state.edit_chat = None
                        st.rerun()

            if st.button("Open Chat", key=f"open_{chat_id}"):

                go_to_chat(chat_id)

    if st.button("⬅ Back"):
        go_home()
       

    with st.sidebar:
        st.title("Navigation")

        if st.button("🏠 Home", use_container_width=True):
            go_home()


# ----------------------------
# DOCUMENT LIBRARY
# ----------------------------
elif st.session_state.page == "document_library":


    st.title("📚 Document Library")

    # ------------------------
    # Upload
    # ------------------------

    uploaded_file = st.file_uploader(
            "Upload PDF",
            type=["pdf"]
        )

    if uploaded_file:

        if st.button("Process Document", type="primary"):

            with st.spinner("Processing..."):

                text = preprocess(uploaded_file)

                store_document(
                    text=text,
                    document_name=uploaded_file.name,
                    api_key=api_key
                )

            st.success("Document added!")

            st.rerun()

    st.divider()

    # ------------------------
    # Existing Documents
    # ------------------------

    conn = sqlite3.connect("chatbot.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT document_id,name,upload_date,status
    FROM documents
    ORDER BY upload_date DESC
    """)

    documents = cursor.fetchall()

    conn.close()

    st.subheader(f"Stored Documents ({len(documents)})")

    for doc_id, name, upload_date, status in documents:

        with st.container(border=True):

            st.markdown(f"### 📄 {name}")

            st.write(f"**Document ID:** {doc_id}")

            st.write(f"**Uploaded:** {upload_date}")

            st.write(f"**Status:** {status}")

            c1, c2 = st.columns(2)

            with c1:

                if st.button(
                    "View",
                    key=f"view_{doc_id}",
                    use_container_width=True
                ):
                    st.info("View feature coming soon.")

            with c2:

                if st.button(
                    "Delete",
                    key=f"delete_{doc_id}",
                    use_container_width=True
                ):

                    conn = sqlite3.connect("chatbot.db")
                    cursor = conn.cursor()

                    cursor.execute(
                        "DELETE FROM documents WHERE document_id=?",
                        (doc_id,)
                    )

                    conn.commit()
                    conn.close()

                    st.success("Document deleted.")

                    st.rerun()
    with st.sidebar:
        st.title("Navigation")

        if st.button("🏠 Home", use_container_width=True):
            go_home()