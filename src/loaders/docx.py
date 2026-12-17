from pathlib import Path
import uuid
from langchain_core.documents import Document

from .base import BaseLoader
from docx import Document as DocxDocument
from docx.table import Table
from docx.text.paragraph import Paragraph

from docx.oxml.text.paragraph import CT_P
from docx.oxml.table import CT_Tbl


class DocxLoader(BaseLoader):

    def _table_to_markdown(self, table, has_header=True):

        rows = [
            [cell.text.strip() for cell in row.cells]
            for row in table.rows
        ]

        if not rows:
            return ""

        column_count = max(len(row) for row in rows)

        rows = [
            row + [""] * (column_count - len(row))
            for row in rows
        ]

        if has_header:
            headers = rows[0]
            body = rows[1:]
        else:
            headers = [
                f"Column {index + 1}"
                for index in range(column_count)
            ]
            body = rows

        def format_row(row):
            cells = [
                cell.replace("|", r"\|").replace("\n", "<br>")
                for cell in row
            ]

            return "| " + " | ".join(cells) + " |"

        separator = (
                "| " + " | ".join(["---"] * column_count) + " |"
        )

        result = [
            format_row(headers),
            separator
        ]

        result.extend(format_row(row) for row in body)

        return "\n".join(result)

    def _iter_block_items(self, document):

        body = document.element.body

        for child in body.iterchildren():

            if isinstance(child, CT_P):
                yield Paragraph(child, document)

            elif isinstance(child, CT_Tbl):
                yield Table(child, document)

    def load(self, path: Path | str) -> list[Document]:
        word_document = DocxDocument(str(path))
        documents = []
        text_buffer = []
        block_index = 0
        table_index = 0

        document_id = str(uuid.uuid4()).split("-")[0]

        def flush_text():

            if not text_buffer:
                return

            documents.append(
                Document(
                    page_content="\n\n".join(text_buffer),
                    metadata={
                        "id": document_id,
                        "source": str(path),
                        "file_name": path.name,
                        "file_type": "docx",
                        "content_type": "text",
                        "block_index": block_index,
                    }
                )
            )

            text_buffer.clear()

        for block in self._iter_block_items(word_document):

            block_index += 1

            if isinstance(block, Paragraph):

                text = block.text.strip()

                if text:
                    text_buffer.append(text)

            elif isinstance(block, Table):

                flush_text()

                table_index += 1

                markdown = self._table_to_markdown(block)

                if markdown.strip():
                    documents.append(
                        Document(
                            page_content=markdown,
                            metadata={
                                "id": document_id,
                                "source": str(path),
                                "file_name": path.name,
                                "file_type": "docx",
                                "content_type": "table",
                                "table_index": table_index,
                                "block_index": block_index,
                            }
                        )
                    )

        flush_text()
