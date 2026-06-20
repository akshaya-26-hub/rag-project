import streamlit as st

st.set_page_config(
    page_title="Enterprise RAG Research Assistant",
    page_icon="📚",
    layout="wide"
)

# Sidebar
with st.sidebar:
    st.header("Admin: Manage Knowledge Base")

    uploaded_file = st.file_uploader(
        "Upload PDF Document",
        type=["pdf"]
    )

    if uploaded_file:
        st.success("Document uploaded successfully")

    st.divider()

    st.subheader("Indexed Documents")
    st.write("database.pdf")
    st.write("research.pdf")

    st.divider()

    st.subheader("Delete Document")
    doc_name = st.text_input("Document Name")

    if st.button("Delete"):
        st.success("Document deleted")

# Main page
st.title("Enterprise RAG Research Assistant")

st.markdown(
    "Enterprise-grade Retrieval Augmented Generation system for document intelligence."
)

query = st.text_area(
    "Ask a question",
    height=120
)

if st.button("Analyze"):

    st.subheader("AI Summary Answer")

    st.write(
        "A relational database stores data in tables consisting of rows and columns. "
        "The relational model was proposed by Edgar F. Codd in 1970."
    )

    st.subheader("Retrieved Knowledge Chunks")

    st.info(
        "Codd proposed the relational data model in 1970."
    )