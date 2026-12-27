from abc import ABC, abstractmethod
from typing import List

from langchain_core.documents import Document
from .config import TOP_K


class BaseRetriever(ABC):

    @abstractmethod
    def retrieve(
            self,
            query: str,
            top_k: int = TOP_K
    ) -> List[Document]:
        raise NotImplementedError()
