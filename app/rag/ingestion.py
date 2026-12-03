from llama_index.core import SimpleDirectoryReader


def load_documents(directory: str):
    reader = SimpleDirectoryReader(input_dir=directory, required_exts=[".pdf"])
    return reader.load_data()
