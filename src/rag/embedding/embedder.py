from langchain_huggingface.embeddings import HuggingFaceEmbeddings


def get_embedding_function() -> HuggingFaceEmbeddings:
    embeddings_function = HuggingFaceEmbeddings(
        model_name="BAAI/bge-m3",
        model_kwargs={
            "device": "cpu"
        },
        encode_kwargs={
            "normalize_embeddings": True,
            "batch_size": 32
        }
    )
    return embeddings_function
