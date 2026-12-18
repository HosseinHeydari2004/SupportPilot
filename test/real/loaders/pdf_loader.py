from docx import document

from src.rag.loaders.pdf import PDFLoader

path = r"D:\منابع LLM\short_course\langchain_new_course\lca-lc-foundations\notebooks\module-2\resources\acmecorp-employee-handbook.pdf"

loader = PDFLoader()
documents = loader.load(path)

print(documents)