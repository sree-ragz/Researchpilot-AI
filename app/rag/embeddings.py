from llama_index.core import Settings
from llama_index.embeddings.huggingface import HuggingFaceEmbedding


def configure_embeddings():
    embedding_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")
    Settings.embed_model = embedding_model
    return embedding_model
