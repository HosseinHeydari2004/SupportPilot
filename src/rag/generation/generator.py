from typing import List

from langchain_core.documents import Document
from langchain_core.language_models import BaseChatModel
from langchain_core.output_parsers import StrOutputParser
from src.llm.factory import get_llm
from .prompt import RAG_PROMPT


class AnswerGenerator:
    def __init__(self, model: BaseChatModel):
        self.chain = RAG_PROMPT | model | StrOutputParser

    def _format_context(self, documents: List[Document]) -> str:
        return "\n\n".join(
            f"source ID: {doc.metadata['chunk_id']}\n"
            f"Content: {doc.page_content}"
            for doc in documents
        )

    def generate(self, questions: str, documents: List[Document]) -> str:
        context = self._format_context(documents)
        return self.chain.invoke(
            {
                "questions": questions,
                "context": context,
            }
        )
