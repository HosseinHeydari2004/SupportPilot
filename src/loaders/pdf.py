from pathlib import Path
import uuid
from langchain_core.documents import Document
from .base import BaseLoader
from pypdf import PdfReader


class PDFLoader(BaseLoader):

    def load(self, path: Path | str) -> list[Document]:
        if isinstance(path, str):
            path = Path(path)

        documents = []
        reader = PdfReader(stream=path)
        document_id = str(uuid.uuid4()).split("-")[0]

        for page_number, page in enumerate(reader.pages):
            text = page.extract_text() or ""
            if not text.strip():
                continue
            metadata = {
                "id": document_id,
                "source": str(path),
                "file_name": path.name,
                "page": page_number + 1,
                "file_type": ".pdf"
            }
            documents.append(
                Document(
                    page_content=text,
                    metadata=metadata
                )
            )
        return documents
