"""Evaluate the RAG search functionality
For each question, let's look at if the expected article is in the K-results
 .venv/bin/python eval/eval_retrieval.py
"""

import importlib.util
import json
from collections import defaultdict
from pathlib import Path

K = 8  # même nombre d'articles que dans demander()

# rag-codes.py contient un tiret : on l'importe via importlib
spec = importlib.util.spec_from_file_location("rag", Path(__file__).parent.parent / "rag-codes.py")
rag = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rag)

if rag.collection.count() == 0:
    rag.indexer(rag.load())


def rechercher(question, k=K):
    vec = rag.embedder.encode([f"query: {question}"], normalize_embeddings=True).tolist()
    res = rag.collection.query(query_embeddings=vec, n_results=k * 2)  # marge : plusieurs chunks par article
    refs = []
    for m in res["metadatas"][0]:
        if m["ref"] not in refs:
            refs.append(m["ref"])
    return refs[:k]


questions = json.loads((Path(__file__).parent / "questions.json").read_text())
stats = defaultdict(lambda: {"n": 0, "trouve": 0, "rr": 0.0})
echecs = []

for q in questions:
    if not q["attendus"]:
        continue  # hors sujet : ça se juge sur la réponse de Claude, pas sur la recherche
    refs = rechercher(q["question"])
    rang = next((i + 1 for i, r in enumerate(refs) if r in q["attendus"]), None)
    for t in (q["type"], "TOTAL"):
        stats[t]["n"] += 1
        if rang:
            stats[t]["trouve"] += 1
            stats[t]["rr"] += 1 / rang
    if not rang:
        echecs.append((q, refs[:3]))

print(f"\n{'type':<15}{'questions':>10}{'trouvé@' + str(K):>12}{'MRR':>8}")
for t, s in sorted(stats.items(), key=lambda x: x[0] == "TOTAL"):
    print(f"{t:<15}{s['n']:>10}{s['trouve'] / s['n']:>12.0%}{s['rr'] / s['n']:>8.2f}")

if echecs:
    print(f"\n--- {len(echecs)} échec(s) ---")
    for q, top in echecs:
        print(f"\nQ : {q['question']}\n   attendu : {', '.join(q['attendus'])}\n   obtenu  : {', '.join(top)}")
