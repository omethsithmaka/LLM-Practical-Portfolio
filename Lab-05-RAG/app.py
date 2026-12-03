
from pathlib import Path
import streamlit as st

from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_chroma import Chroma


# --------------------------------------------------
# PROJECT FOLDERS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DB_DIR = BASE_DIR / "chroma_db"

DATA_DIR.mkdir(exist_ok=True)
DB_DIR.mkdir(exist_ok=True)


# --------------------------------------------------
# STREAMLIT PAGE SETTINGS
# --------------------------------------------------

st.set_page_config(
    page_title="University Learning Assistant",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 University Learning Assistant")

st.write(
    "Upload university PDFs and ask questions in English or Sinhala."
)


# --------------------------------------------------
# LOAD OLLAMA MODELS
# --------------------------------------------------

@st.cache_resource
def load_models():

    embeddings = OllamaEmbeddings(
        model="qwen3-embedding:0.6b"
    )

    llm = ChatOllama(
        model="llama3.2:3b",
        temperature=0
    )

    return embeddings, llm


# --------------------------------------------------
# CONNECT TO CHROMADB
# --------------------------------------------------

embeddings, llm = load_models()


def get_vectorstore():

    return Chroma(
        collection_name="university_documents",
        embedding_function=embeddings,
        persist_directory=str(DB_DIR)
    )


# --------------------------------------------------
# PDF UPLOAD SECTION
# --------------------------------------------------

st.sidebar.header("📄 Upload Documents")

uploaded_files = st.sidebar.file_uploader(
    "Choose PDF files",
    type=["pdf"],
    accept_multiple_files=True
)


if st.sidebar.button("Process uploaded PDFs"):

    if not uploaded_files:

        st.sidebar.warning(
            "Please upload at least one PDF."
        )

    else:

        vectorstore = get_vectorstore()

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )

        processed = 0

        with st.spinner("Processing PDF documents..."):

            for uploaded_file in uploaded_files:

                file_path = DATA_DIR / Path(
                    uploaded_file.name
                ).name

                file_path.write_bytes(
                    uploaded_file.getvalue()
                )

                loader = PyMuPDFLoader(
                    str(file_path)
                )

                documents = loader.load()

                chunks = splitter.split_documents(
                    documents
                )

                if chunks:

                    vectorstore.add_documents(chunks)

                    processed += 1

        st.sidebar.success(
            f"Successfully processed {processed} PDF file(s)."
        )


# --------------------------------------------------
# CHAT SECTION
# --------------------------------------------------

st.divider()

st.subheader("💬 Ask your university documents")


if "messages" not in st.session_state:

    st.session_state.messages = []


# Display previous chat messages

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# --------------------------------------------------
# USER QUESTION
# --------------------------------------------------

question = st.chat_input(
    "Type your question in English or Sinhala..."
)


if question:

    # Display user question

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):

        st.markdown(question)


    # --------------------------------------------------
    # RETRIEVAL AND GENERATION
    # --------------------------------------------------

    with st.chat_message("assistant"):

        with st.spinner("Searching university documents..."):

            try:

                vectorstore = get_vectorstore()

                # Check whether documents exist

                document_count = vectorstore._collection.count()

                if document_count == 0:

                    answer = (
                        "No documents found. "
                        "Please upload and process a university PDF first."
                    )

                else:

                    # Retrieve relevant document chunks

                    docs = vectorstore.similarity_search(
                        question,
                        k=4
                    )

                    context = "\n\n".join(
                        doc.page_content for doc in docs
                    )


                    # Detect Sinhala language

                    is_sinhala = any(
                        "\u0D80" <= char <= "\u0DFF"
                        for char in question
                    )


                    if is_sinhala:

                        language_instruction = (
                            "Answer in clear, natural Sinhala. "
                            "Do not repeat words or sentences. "
                            "Give a concise and helpful answer."
                        )

                    else:

                        language_instruction = (
                            "Answer in clear English. "
                            "Do not repeat words or sentences. "
                            "Give a concise and helpful answer."
                        )


                    # RAG PROMPT

                    prompt = f"""
You are a helpful bilingual university learning assistant.

{language_instruction}

Use only the information provided in the document context.
Do not invent facts or information.
If the answer is not available in the context,
clearly say that you could not find the information.

DOCUMENT CONTEXT:

{context}

USER QUESTION:

{question}

ANSWER:
"""


                    # Generate answer using Ollama

                    response = llm.invoke(prompt)

                    answer = response.content

                st.markdown(answer)


            except Exception as error:

                answer = (
                    f"An error occurred: {error}"
                )

                st.error(answer)


    # Save assistant response

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )
