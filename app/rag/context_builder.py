def build_context(results):
    context_parts = []
    sources = []

    for i, result in enumerate(results, start=1):
        metadata = result.node.metadata

        file_name = (
            metadata.get("file_name")
            or metadata.get("file_path")
            or "Unknown source"
        )

        source_id = f"S{i}"
        chunk_text = result.node.text

        context_parts.append(
            f"""
            [{source_id}]
            Source: {file_name}

            Content:
            {chunk_text}
            """
        )

        sources.append({
            "source_id": source_id,
            "file_name": file_name,
            "text": chunk_text,
            "relevance_score": result.score,
        })

    context = "\n\n".join(context_parts)

    return context, sources