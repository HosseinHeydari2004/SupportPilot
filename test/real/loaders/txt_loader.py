from src.rag.loaders.txt import TxtLoader

path = r"C:\Users\hosse\OneDrive\Desktop\New Text Document.txt"

loader = TxtLoader()
documents = loader.load(path)
print(documents[0].metadata.get("id"))
