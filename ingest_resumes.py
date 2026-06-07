from pathlib import Path

from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document

from filesystem_mcp_server import server
from mcp_client import MCPClient


# =====================================================
# MCP Client
# =====================================================

client = MCPClient(server)


# =====================================================
# Load Resumes using MCP
# =====================================================

print("\nLoading resumes from MCP Server...")

resume_files = client.call(
    "list_resumes"
)

documents = []

for file in resume_files:

    try:

        # Read resume content through MCP
        content = client.call(
            "read_resume",
            {
                "file_path": file
            }
        )

        # Convert string path to Path object
        file_path = Path(file)

        # Extract metadata
        category = file_path.parent.name
        candidate_name = file_path.stem

        metadata = {
            "candidate_id": candidate_name,
            "name": candidate_name,
            "category": category
        }

        doc = Document(
            page_content=content,
            metadata=metadata
        )

        documents.append(doc)

        print(
            f"Loaded Resume: {candidate_name} "
            f"({category})"
        )

    except Exception as e:

        print(
            f"Failed to process {file}: {e}"
        )


print(
    f"\nTotal Resumes Loaded: {len(documents)}"
)


# =====================================================
# Create Chroma Vector Database
# =====================================================

print("\nCreating ChromaDB...")

vectorstore = Chroma.from_documents(
    documents=documents,
    embedding=OpenAIEmbeddings(),
    persist_directory="vector_db"
)

print(
    "\nChromaDB created successfully."
)

print(
    f"Indexed {len(documents)} resumes."
)