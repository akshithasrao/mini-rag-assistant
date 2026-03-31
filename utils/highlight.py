import re

def highlight_text(text, query):
    words = [w.strip() for w in query.split() if len(w.strip()) > 2]
    highlighted = text

    for word in words:
        pattern = re.compile(re.escape(word), re.IGNORECASE)
        highlighted = pattern.sub(
            lambda m: f"<mark>{m.group(0)}</mark>",
            highlighted
        )

    return highlighted