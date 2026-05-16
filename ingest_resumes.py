from pathlib import Path

from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document


# -----------------------------------------
# Load Resume Files
# -----------------------------------------

resume_files = list(
    Path("data/resumes").rglob("*.txt")
)

documents = []

for file in resume_files:

    content = file.read_text(
        encoding="utf-8"
    )

    category = file.parent.name

    metadata = {
        "candidate_id": file.stem,
        "name": file.stem,
        "category": category
    }

    doc = Document(
        page_content=content,
        metadata=metadata
    )

    documents.append(doc)

print(f"Loaded {len(documents)} resumes")

# -----------------------------------------
# Create NEW ChromaDB
# -----------------------------------------

vectorstore = Chroma.from_documents(
    documents=documents,
    embedding=OpenAIEmbeddings(),
    persist_directory="vector_db"
)

print("ChromaDB created successfully")