from pathlib import Path
from .base import BaseLoader
from langchain_core.documents import Document
import uuid


class TxtLoader(BaseLoader):

    def load(self, path: Path | str) -> list[Document]:
        if isinstance(path, str):
            path = Path(path)

        text = path.read_text(encoding="utf-8")
        if not text.strip():
            raise ValueError("Text file is empty")

        metadata = {
            "id": str(uuid.uuid4()).split("-")[0],
            "source": str(path),
            "file_name": path.name,
            "file_type": ".txt",
        }

        return [Document(
            page_content=text,
            metadata=metadata,
        )]
