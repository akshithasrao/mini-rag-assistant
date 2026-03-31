def get_confidence_label(avg_score):
    if avg_score <= 0.5:
        return "High"
    elif avg_score <= 1.0:
        return "Medium"
    else:
        return "Low"

def calculate_confidence(retrieved_docs):
    if not retrieved_docs:
        return 0.0, "Low"

    scores = [score for doc, score in retrieved_docs]
    avg_score = sum(scores) / len(scores)
    label = get_confidence_label(avg_score)

    return avg_score, label