import re
from difflib import SequenceMatcher

def sliding_window(text, window_size=500, overlap=100):
    chunks = []
    i = 0
    while i < len(text):
        chunks.append(text[i:i+window_size])
        i += (window_size - overlap)
    return chunks

def summarize(text):
    return text.split(".")[0]

def categorize(text):
    if "AI" in text or "model" in text:
        return "Technology"
    return "General"

def distill(text):
    words = re.findall(r'\b\w+\b', text.lower())
    return list(set(words[:10]))

def similarity(a, b):
    return SequenceMatcher(None, a, b).ratio()

class KnowledgePyramid:
    def __init__(self):
        self.data = []

    def build(self, text):
        chunks = sliding_window(text)
        for chunk in chunks:
            self.data.append({
                "raw": chunk,
                "summary": summarize(chunk),
                "category": categorize(chunk),
                "distilled": distill(chunk)
            })

    def query(self, q):
        best = None
        best_score = 0

        for entry in self.data:
            for key in ["raw", "summary", "category"]:
                score = similarity(q, str(entry[key]))
                if score > best_score:
                    best_score = score
                    best = entry

        return best

if __name__ == "__main__":
    text = "AI is transforming industries. Machine learning is widely used in finance."

    kp = KnowledgePyramid()
    kp.build(text)

    result = kp.query("What is AI?")
    print(result)