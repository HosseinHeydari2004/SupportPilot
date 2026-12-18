from pathlib import Path
import uuid

import pymupdf

from langchain_core.documents import Document
from .base import BaseLoader


class PDFLoader(BaseLoader):

    def load(self, path: Path | str) -> list[Document]:

        if isinstance(path, str):
            path = Path(path)

        documents = []
        document_id = str(uuid.uuid4()).split("-")[0]
        table_index = 0

        pdf = pymupdf.open(str(path))

        try:
            for page_number, page in enumerate(pdf, start=1):

                tables = page.find_tables().tables

                table_bboxes = [
                    table.bbox for table in tables
                ]

                segments = []

                # Extract text blocks outside table regions
                for block in page.get_text("blocks", sort=True):

                    if len(block) < 5:
                        continue

                    x0, y0, x1, y1, text = block[:5]

                    if len(block) > 6 and block[6] != 0:
                        continue

                    center_x = (x0 + x1) / 2
                    center_y = (y0 + y1) / 2

                    inside_table = any(
                        tx0 <= center_x <= tx1
                        and ty0 <= center_y <= ty1
                        for tx0, ty0, tx1, ty1 in table_bboxes
                    )

                    if inside_table or not text.strip():
                        continue

                    segments.append(
                        (y0, x0, "text", text.strip())
                    )

                # Add detected tables
                for table in tables:
                    table_index += 1

                    x0, y0, x1, y1 = table.bbox

                    segments.append(
                        (y0, x0, "table", table)
                    )

                # Sort text and tables by page position
                segments.sort(
                    key=lambda item: (item[0], item[1])
                )

                text_buffer = []
                text_start_index = None

                def flush_text():

                    nonlocal text_start_index

                    if not text_buffer:
                        return

                    metadata = {
                        "id": document_id,
                        "source": str(path),
                        "file_name": path.name,
                        "page": page_number,
                        "file_type": ".pdf",
                        "content_type": "text",
                        "block_index": text_start_index
                    }

                    documents.append(
                        Document(
                            page_content="\n\n".join(text_buffer),
                            metadata=metadata
                        )
                    )

                    text_buffer.clear()
                    text_start_index = None

                for block_index, segment in enumerate(
                        segments, start=1
                ):

                    _, _, content_type, content = segment

                    if content_type == "text":

                        if not text_buffer:
                            text_start_index = block_index

                        text_buffer.append(content)

                    else:

                        flush_text()

                        markdown = content.to_markdown()

                        if not markdown.strip():
                            continue

                        metadata = {
                            "id": document_id,
                            "source": str(path),
                            "file_name": path.name,
                            "page": page_number,
                            "file_type": ".pdf",
                            "content_type": "table",
                            "table_index": table_index,
                            "block_index": block_index
                        }

                        documents.append(
                            Document(
                                page_content=markdown,
                                metadata=metadata
                            )
                        )

                flush_text()

        finally:
            pdf.close()

        return documents
