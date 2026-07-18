from pathlib import Path

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_google_genai import GoogleGenerativeAIEmbeddings

from config import GEMINI_API_KEY

BASE_DIR = Path(__file__).parent

STYLE_GUIDES_DIR = BASE_DIR / "style_guides"
REMOTION_DOCS_DIR = BASE_DIR / "remotion_docs"

CHROMA_DB_DIR = BASE_DIR / "chroma_db"

embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-2",
    google_api_key=GEMINI_API_KEY,
)

def load_documents() -> list[Document]:
    """
    Reads every .txt document from the RAG folders
    and converts them into LangChain Documents.
    """

    documents = []

    folders = [
        STYLE_GUIDES_DIR,
        REMOTION_DOCS_DIR,
    ]

    for folder in folders:

        for file in folder.glob("*.txt"):

            text = file.read_text(encoding="utf-8")

            documents.append(
                Document(
                    page_content=text,
                    metadata={
                        "source": file.name,
                        "category": folder.name,
                    },
                )
            )

    return documents

def build_vector_store():
    """
    Creates the vector database from all RAG documents.
    Run this only when documents are added or updated.
    """

    documents = load_documents()

    vector_db = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        persist_directory=str(CHROMA_DB_DIR),
    )

    return vector_db

_vector_db = None


def load_vector_store():
    """
    Loads the existing Chroma database.
    """

    global _vector_db

    if _vector_db is None:

        _vector_db = Chroma(
            persist_directory=str(CHROMA_DB_DIR),
            embedding_function=embeddings,
        )

    return _vector_db

def search_documents(query: str, k: int = 3):
    """
    Returns the top-k most relevant documents.
    """

    vector_db = load_vector_store()

    return vector_db.similarity_search(
        query=query,
        k=k,
    )

if __name__ == "__main__":

    print("Loading documents...")

    docs = load_documents()

    print(f"Loaded {len(docs)} documents.")

    build_vector_store()

    print("Chroma vector database created successfully!")