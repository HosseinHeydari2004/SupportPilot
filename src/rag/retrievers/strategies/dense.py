from typing import List

from langchain_core.documents import Document
from src.rag.vector_stores.chroma_store import ChromaVectorStore
from ..base import BaseRetriever
from ..config import TOP_K, DENSE_TOP_K


class DenseRetriever(BaseRetriever):

    def __init__(self, vector_store: ChromaVectorStore) -> None:
        self.vector_store = vector_store.get_vector_store()

    def retrieve(
            self,
            query: str,
            top_k: int = TOP_K
    ) -> List[Document]:
        return self.vector_store.similarity_search(
            query=query,
            k=top_k
        )
