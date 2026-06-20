from vectorstore import load_index

def retrieve(query):
    db = load_index()

    docs = db.similarity_search(query, k=3)

    return [doc.page_content for doc in docs]