from llama_index.core.node_parser import SentenceSplitter


def split_documents(documents, chunk_size: int = 512, chunk_overlap: int = 50):
    splitter = SentenceSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    return splitter.get_nodes_from_documents(documents)
