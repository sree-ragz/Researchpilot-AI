def check_answer_relevancy(answer: str, keywords: list[str]) -> float:
    if not keywords:
        return 0.0

    answer_words = set(answer.lower().split())

    matched = sum(
        1 for keyword in keywords
        if keyword.lower() in answer_words
    )

    return matched / len(keywords)