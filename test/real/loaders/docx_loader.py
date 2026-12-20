from src.rag.loaders.docx import DocxLoader
from src.rag.loaders.pdf import PDFLoader

path = f"r{input("please input the path of the pdf file: ")}"

loader = PDFLoader()
documents = loader.load(path)

assert len(documents) >= 1
assert documents[0].metadata.get("source") == str(path)