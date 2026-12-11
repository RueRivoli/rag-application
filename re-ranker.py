import html

import anthropic
import chromadb
import datasets
from ragoon import load_datasets
from sentence_transformers import CrossEncoder, SentenceTransformer

CODES = [
    "louisbrulenaudet/code-civil",
    "louisbrulenaudet/code-artisanat",
    "louisbrulenaudet/code-action-sociale-familles",
]
N_CANDIDATS = 40

embedder = SentenceTransformer("intfloat/multilingual-e5-base", device="mps")
reranker = CrossEncoder("BAAI/bge-reranker-v2-m3", device="mps", max_length=512)
db = chromadb.PersistentClient(path="./index")
collection = db.get_or_create_collection("codes", metadata={"hnsw:space": "cosine"})
client = anthropic.Anthropic()


def load():
    dsl = load_datasets(req=CODES, streaming=False)
    dsl = [d["train"] if isinstance(d, datasets.DatasetDict) else d for d in dsl]
    # On ne garde que les colonnes utiles (les codes n'ont pas forcément toutes les mêmes)
    cols = ["id", "ref", "num", "title_main", "fullSectionsTitre", "texte", "etat"]
    ds = datasets.concatenate_datasets([d.select_columns(cols) for d in dsl])
    return ds.filter(lambda r: r["etat"] == "VIGUEUR" and r["texte"])  # articles en vigueur


# --- 2. Chunk : 1 article = 1 chunk except if it's too long
def create_chunks(texte, size=1500, overlap=200):
    if len(texte) <= size:
        return [texte]
    return [texte[i:i + size] for i in range(0, len(texte), size - overlap)]


# --- 3. Indexation ---
def indexer(ds, batch=256):
    ids, docs, metas = [], [], []
    for r in ds:
        sections = html.unescape(r["fullSectionsTitre"] or "")
        for i, morceau in enumerate(create_chunks(r["texte"])):
            ids.append(f"{r['id']}-{i}")
            # La référence et le chemin (Livre > Titre > Chapitre) aident beaucoup la recherche
            docs.append(f"{r['ref']}\n{sections}\n\n{morceau}")
            metas.append({"ref": r["ref"], "code": r["title_main"], "num": r["num"]})

    for s in range(0, len(ids), batch):
        vecs = embedder.encode(
            [f"passage: {d}" for d in docs[s:s + batch]], normalize_embeddings=True
        ).tolist()
        collection.upsert(
            ids=ids[s:s + batch],
            documents=docs[s:s + batch],
            embeddings=vecs,
            metadatas=metas[s:s + batch],
        )
        print(f"{min(s + batch, len(ids))}/{len(ids)} chunks indexés")


# --- 4. Question ---
def rechercher(question, k=N_CANDIDATS, code=None):
    q_vec = embedder.encode([f"query: {question}"], normalize_embeddings=True).tolist()
    res = collection.query(
        query_embeddings=q_vec,
        n_results=k,
        where={"code": code} if code else None,  # ex: code="Code de l'artisanat"
    )

    docs, metas = res["documents"][0], res['metadatas'][0]

    scores = reranker.predict([(question, d) for d in docs])

    classes = sorted(zip(scores, docs, metas), key=lambda x:x[0], reverse=True)
    return [{"score": s, **m, "doc": float(s)} for s, d, m in classes[:k]]

def demander(question):
    res = rechercher(question)
    context = "\n\n".join(f'<article ref={r["ref"]}>{r["doc"]}</article>' for r in res)
    prompt = f"""Tu es un assistant juridique. Réponds à la question uniquement à partir des articles de loi ci-dessous.
Cite la référence de chaque article que tu utilises (ex : « Code de l'artisanat, art. L111-1 »).
Si les articles ne permettent pas de répondre, dis-le clairement.

<articles>
{context}
</articles>
Question : {question}"""

    with client.beta.messages.stream(
        model="claude-sonnet-5-5",
        max_tokens=16000,
        output_config={"effort": "low"},
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        messages=[{"role": "user", "content": prompt}],
    ) as stream:
        for morceau in stream.text_stream:
            print(morceau, end="", flush=True)
        final = stream.get_final_message()
    print()
    if final.stop_reason == "refusal":
        print("[Requête refusée]")

    print("\nSources (score re-ranker) :")
    for r in resultats:
        print(f"  {r['score']:6.3f}  {r['ref']}")


if __name__ == "__main__":
    if collection.count() == 0:
        indexer(load())
    demander("Mon voisin a abîmé ma voiture par sa faute, doit-il payer les réparations ?")
