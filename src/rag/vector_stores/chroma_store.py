from ..embedding.embedder import get_embedding_function
from pathlib import Path
from langchain_huggingface.embeddings import HuggingFaceEmbeddings
from langchain_chroma.vectorstores import Chroma
from typing import List, Optional
from langchain_core.documents import Document


class ChromaVectorStore:

    def __init__(
            self,
            collection_name: str = None,
            embedding_function: HuggingFaceEmbeddings = None,
            persist_directory: str = None
    ):
        self._collection_name = collection_name or "Chroma_Store"
        self._embedding_function = embedding_function or get_embedding_function()
        self._persist_directory = persist_directory or Path(__file__).parent.parent.parent.parent / "vector_store"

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

    def count_documents(self) -> int:
        return self.vector_store._collection.count()

    def delete_by_source(self, source: str) -> None:
        self.vector_store.delete(where={"source": source})

    def get_vector_store(self) -> Chroma:
        return self.vector_store

    def get_documents(self) -> List[Document]:
        data = self.vector_store.get(
            include=["documents", "metadatas"]
        )
        return [Document(
            id=doc_id,
            page_content=text,
            metadata=metadata or {}
        )
            for doc_id, text, metadata in zip(data["ids"], data["documents"], data["metadatas"])]
