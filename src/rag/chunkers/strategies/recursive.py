import uuid

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from ..config import CHUNK_SIZE, CHUNK_OVERLAP, LENGTH_FUNCTION, SEPERATOR
from ..base import BaseChunker


class RecursiveChunker(BaseChunker):

    def __init__(self):
        self.splitter = RecursiveCharacterTextSplitter(
            separators=SEPERATOR,
            length_function=LENGTH_FUNCTION,
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP,
        )

    def chunk(self, documents: list[Document]) -> list[Document]:
        valid_documents = [
            doc for doc in documents
            if doc.page_content.strip()
        ]

        chunks = self.splitter.split_documents(valid_documents)

        for index, chunk in enumerate(chunks):
            chunk.metadata["chunk_id"] = str(uuid.uuid4())
            chunk.metadata["chunk_index"] = index

        return chunks
