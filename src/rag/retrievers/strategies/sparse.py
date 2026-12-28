from typing import List

from ..base import BaseRetriever
from ..config import TOP_K
from langchain_core.documents import Document
from langchain_community.retrievers import BM25Retriever
from src.rag.vector_stores.chroma_store import ChromaVectorStore


class SparseRetriever(BaseRetriever):

    def __init__(
            self,
            vector_store: ChromaVectorStore,
    ) -> None:
        self._vector_store = vector_store
        self._retriever = None
        self.refresh()

    def refresh(self) -> None:
        documents = self._vector_store.get_documents()
        self._retriever = (BM25Retriever.from_documents(documents=documents) if documents else None)

    def retrieve(
            self,
            query: str,
            top_k: int = TOP_K
    ) -> List[Document]:
        retriever = self._retriever
        if retriever is None:
            return []

        return retriever.model_copy(
            update={
                "k": top_k,
            }
        ).invoke(query)
