from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings


vectorstore = Chroma(
    persist_directory="vector_db",
    embedding_function=OpenAIEmbeddings()
)


def rag_search_candidates(query: str, k: int = 20):

    docs = vectorstore.similarity_search(
        query=query,
        k=k
    )

    candidates = []

    for doc in docs:

        candidates.append({
            "candidate_id": doc.metadata.get(
                "candidate_id"
            ),
            "name": doc.metadata.get(
                "name"
            ),
            "category": doc.metadata.get(
                "category"
            ),
            "content": doc.page_content
        })

    return candidates