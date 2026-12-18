from langchain_core.documents import Document

from ..config import CHUNK_SIZE, CHUNK_OVERLAP, LENGTH_FUNCTION, SEPERATOR
from ..base import BaseChunker
from langchain_text_splitters import RecursiveCharacterTextSplitter


class RecursiveChunker(BaseChunker):

    def chunk(self, document: list[Document]) -> list[Document]:
        chunks = list[Document] = []
        chunker = RecursiveCharacterTextSplitter(
            separator=SEPERATOR,
            length_function=LENGTH_FUNCTION,
            chunk_size=CHUNK_SIZE,
            overlap=CHUNK_OVERLAP,
        )
        for doc in document:
            text = doc.page_content.strip()
            if not text:
                continue
            page_metadata = dict(doc.metadata)
            page_document = Document(
                page_content=text,
                metadata=page_metadata,
            )
            page_chunk = chunker.split_documents([page_document])
            chunks.append(page_chunk)
        return chunks
