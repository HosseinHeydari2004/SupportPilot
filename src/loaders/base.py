from pathlib import Path
from abc import ABC, abstractmethod
from typing import TypeAlias, Iterable
from langchain_core.documents import Document

class BaseLoader(ABC):

    @abstractmethod
    def load(self, path: Path | str) -> list[Document]:
        raise NotImplementedError
