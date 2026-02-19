def extract_key_passages(full_text: str, query: str, max_passages: int = 5, passage_length: int = 300) -> list[str]:
    """
    Splits text into chunks and returns the most relevant ones based on keyword overlap with the query.
    Simple but effective for hackathon scope.
    """
    if not full_text:
        return []

    # Split into chunks
    words = full_text.split()
    chunk_size = passage_length // 5  # approx words per chunk
    chunks = [" ".join(words[i:i+chunk_size]) for i in range(0, len(words), chunk_size)]

    # Score each chunk by keyword overlap with query
    query_keywords = set(query.lower().split())

    def score_chunk(chunk):
        chunk_words = set(chunk.lower().split())
        return len(query_keywords & chunk_words)

    scored = sorted(chunks, key=score_chunk, reverse=True)
    return scored[:max_passages]