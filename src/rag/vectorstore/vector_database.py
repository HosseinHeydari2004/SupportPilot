from ..embedding.embedder import get_embedding_function
from pathlib import Path
from langchain_huggingface.embeddings import HuggingFaceEmbeddings
from langchain_chroma.vectorstores import Chroma
from typing import List
from langchain_core.documents import Document


class ChromaVectorStore:

    def __init__(
            self,
            collection_name: str,
            embedding_function: HuggingFaceEmbeddings = get_embedding_function(),
            persist_directory: str = Path(__file__).parent.parent.parent.parent / "vector_store"
    ):
        self._collection_name = collection_name
        self._embedding_function = embedding_function
        self._persist_directory = persist_directory

        self.vector_store = Chroma(
            collection_name=self._collection_name,
            embedding_function=self._embedding_function,
            persist_directory=self._persist_directory,
        )

    def add_documents(self, documents: List[Document]) -> None:
        chunks_id = [
            document.metadata['chunk_id']
            for document in documents
        ]
        self.vector_store.add_documents(
            documents=documents,
            ids=chunks_id
        )

    def update_document(self, ids: str, documents: Document) -> None:
        self.vector_store.update_document(
            ids=ids,
            documents=documents
        )
