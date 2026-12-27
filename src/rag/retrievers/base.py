from abc import ABC, abstractmethod
from typing import List

from langchain_core.documents import Document


class BaseRetriever(ABC):

    @abstractmethod
    def retrieve(
            self,
            query: str,
            top_k: int = 5
    ) -> List[Document]:
        raise NotImplementedError()
