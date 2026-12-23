import re


TOPICS = (
    (r"\b(?:common cold|colds?)\b", "Common Cold", "https://medlineplus.gov/commoncold.html"),
    (r"\b(?:flu|influenza)\b", "Flu", "https://medlineplus.gov/flu.html"),
    (r"\bheadaches?\b", "Headache", "https://medlineplus.gov/headache.html"),
)


class ChatBot:
    def get_response(self, message):
        matches = [
            f"{title} ({url})"
            for pattern, title, url in TOPICS
            if re.search(pattern, message, re.IGNORECASE)
        ]
        if matches:
            return "MedlinePlus topics: " + "; ".join(matches)
        if re.fullmatch(r"\s*(?:hello|hi|help)[.!?]?\s*", message, re.IGNORECASE):
            return "Try a topic such as common cold, influenza, or headache."
        return "No matching topic. Try common cold, influenza, or headache."

