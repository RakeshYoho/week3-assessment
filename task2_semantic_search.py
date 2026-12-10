# Task 2 - Keyword search vs semantic (meaning-based) search
# Install first: pip install sentence-transformers numpy
import numpy as np
from sentence_transformers import SentenceTransformer

faqs = [
    "How do I reset my password?",
    "How to connect to the company VPN?",
    "My laptop is not turning on, who should I contact?",
    "How do I request access to a shared folder?",
    "How do I unlock my account after failed sign-in attempts?",
    "On which date is the monthly salary deposited into my bank account?",
    "How can I download my payslip?",
    "How do I submit tax investment proofs?",
    "What is the policy for working remotely from home?",
    "How many paid leave days do I get per year?",
    "How do I apply for sick leave?",
    "What are the office working hours?",
]

model = SentenceTransformer("all-MiniLM-L6-v2")
faq_vectors = model.encode(faqs)

def cosine_similarity(a, b):
    # how close two vectors point: 1 = same meaning, 0 = unrelated
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def semantic_search(query, top_k=3):
    q = model.encode(query)
    scores = [(cosine_similarity(q, v), text) for v, text in zip(faq_vectors, faqs)]
    return sorted(scores, reverse=True)[:top_k]

def keyword_search(query):
    # only finds FAQs that share an exact whole word with the query (ignoring tiny words)
    skip = {"i", "a", "is", "in", "to", "the", "of", "my", "do", "how", "when", "on"}
    words = set(query.lower().split()) - skip
    return [f for f in faqs if words & set(f.lower().replace("?", "").replace(",", "").split())]

for q in ["I cannot log in", "when is salary credited", "work from home rules"]:
    print("\nQuery:", q)
    print("Keyword :", keyword_search(q))
    print("Semantic:")
    for score, text in semantic_search(q):
        print(f"   {score:.2f}  {text}")
