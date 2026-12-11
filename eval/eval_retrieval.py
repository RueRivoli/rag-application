"""Evaluate the RAG search functionality
For each question, let's look at if the expected article is in the K-results

    .venv/bin/python eval/eval_retrieval.py                 # évalue rag-codes.py
    .venv/bin/python eval/eval_retrieval.py mon-autre-rag.py

Le rapport est écrit dans eval/results/<nom-du-rag>.md (un fichier par RAG, écrasé à chaque run).
Le module évalué doit exposer `embedder` et `collection` (avec une métadonnée "ref" par chunk).
"""

import importlib.util
import json
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

K = 8  # même nombre d'articles que dans demander()

ROOT = Path(__file__).parent.parent
rag_path = ROOT / (sys.argv[1] if len(sys.argv) > 1 else "rag-codes.py")
nom_rag = rag_path.stem

# les noms de fichiers contiennent un tiret : on importe via importlib
spec = importlib.util.spec_from_file_location("rag", rag_path)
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
detail = []  # (question, rang, refs)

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
    detail.append((q, rang, refs))

lignes_stats = [
    (t, s["n"], s["trouve"] / s["n"], s["rr"] / s["n"])
    for t, s in sorted(stats.items(), key=lambda x: (x[0] == "TOTAL", x[0]))
]
echecs = [(q, refs) for q, rang, refs in detail if not rang]

# --- Console ---
print(f"\n{'type':<15}{'questions':>10}{'trouvé@' + str(K):>12}{'MRR':>8}")
for t, n, taux, mrr in lignes_stats:
    print(f"{t:<15}{n:>10}{taux:>12.0%}{mrr:>8.2f}")

if echecs:
    print(f"\n--- {len(echecs)} échec(s) ---")
    for q, refs in echecs:
        print(f"\nQ : {q['question']}\n   attendu : {', '.join(q['attendus'])}\n   obtenu  : {', '.join(refs[:3])}")

# --- Rapport markdown ---
cell = lambda s: s.replace("|", "\\|")  # noqa: E731
md = [
    f"# Éval retrieval : `{rag_path.name}`",
    "",
    f"- Date : {datetime.now():%Y-%m-%d %H:%M}",
    f"- K : {K}",
    f"- Chunks dans l'index : {rag.collection.count()}",
    "",
    "## Résumé",
    "",
    f"| type | questions | trouvé@{K} | MRR |",
    "|---|---:|---:|---:|",
    *(f"| {t} | {n} | {taux:.0%} | {mrr:.2f} |" for t, n, taux, mrr in lignes_stats),
    "",
    "## Détail par question",
    "",
    "| # | type | question | attendu | rang |",
    "|---:|---|---|---|---:|",
    *(
        f"| {i} | {q['type']} | {cell(q['question'])} | {cell(', '.join(q['attendus']))} | {rang or '—'} |"
        for i, (q, rang, _) in enumerate(detail, 1)
    ),
    "",
    f"## Échecs ({len(echecs)})",
    "",
]
for q, refs in echecs:
    md += [
        f"- **{q['question']}**",
        f"  - attendu : {', '.join(q['attendus'])}",
        f"  - obtenu (top 3) : {', '.join(refs[:3])}",
    ]

out = Path(__file__).parent / "results" / f"{nom_rag}.md"
out.parent.mkdir(exist_ok=True)
out.write_text("\n".join(md) + "\n")
print(f"\nRapport écrit dans {out.relative_to(ROOT)}")
