from typing import List

from langchain_classic.retrievers.ensemble import EnsembleRetriever
from langchain_core.runnables import RunnableLambda

from ..config import (
    TOP_K,
    DENSE_TOP_K,
    DENSE_WEIGHT,
    RRF_K,
    SPARSE_TOP_K,
    SPARSE_WEIGHT
)
from langchain_core.documents import Document
from ..base import BaseRetriever
from .dense import DenseRetriever
from .sparse import SparseRetriever


class HybridRetriever(BaseRetriever):

    def __init__(
            self,
            dense_retriever: BaseRetriever = DenseRetriever(),
            sparse_retriever: BaseRetriever = SparseRetriever(),
    ) -> None:
        self.dense_retriever = dense_retriever
        self.sparse_retriever = sparse_retriever

    def retrieve(
            self,
            query: str,
            top_k: int = TOP_K
    ) -> List[Document]:
        ensemble = EnsembleRetriever(
            retrievers=[
                RunnableLambda(
                    lambda q: self.dense_retriever.retrieve(
                        q, max(DENSE_TOP_K, top_k)
                    )
                ),
                RunnableLambda(
                    lambda q: self.sparse_retriever.retrieve(
                        q, max(SPARSE_TOP_K, top_k)
                    )
                )
            ],
            weights=[DENSE_WEIGHT, SPARSE_WEIGHT],
            c=RRF_K,
            id_key="chunk_id"
        )
        return ensemble.invoke(query)
