# pip install chromadb sentence-transformers anthropic pypdf
import chromadb
from sentence_transformers import SentenceTransformer
from pypdf import PdfReader
import anthropic

# --- 1. Indexation ---
embedder = SentenceTransformer("intfloat/multilingual-e5-base", device="mps")
db = chromadb.PersistentClient(path="./index")
collection = db.get_or_create_collection("docs")

def chunk(text, size=800, overlap=150):
    return [text[i:i + size] for i in range(0, len(text), size - overlap)]

def indexer_pdf(path):
    texte = "\n".join(p.extract_text() or "" for p in PdfReader(path).pages)
    morceaux = chunk(texte)
    vecteurs = embedder.encode([f"passage: {m}" for m in morceaux]).tolist()
    collection.add(
        ids=[f"{path}-{i}" for i in range(len(morceaux))],
        documents=morceaux,
        embeddings=vecteurs,
        metadatas=[{"source": path, "chunk": i} for i in range(len(morceaux))],
    )

# --- 2. Requête ---
client = anthropic.Anthropic()  # lit ANTHROPIC_API_KEY

def demander(question, k=5):
    q_vec = embedder.encode([f"query: {question}"]).tolist()
    res = collection.query(query_embeddings=q_vec, n_results=k)
    contexte = "\n\n---\n\n".join(res["documents"][0])

    prompt = f"""Réponds à la question uniquement à partir des extraits ci-dessous.
    Si la réponse n'y figure pas, dis-le.

    <extraits>
    {contexte}
    </extraits>

Question : {question}"""

    with client.messages.stream(
        model="claude-sonnet-5-5",
        max_tokens=4096,
        output_config={"effort": "low"},  # moins de réflexion = réponse plus rapide
        messages=[{"role": "user", "content": prompt}],
    ) as stream:
        for morceau in stream.text_stream:  # affiche le texte au fur et à mesure
            print(morceau, end="", flush=True)
    print()

if collection.count() == 0: indexer_pdf("french.pdf")
demander("Quelles sont les meilleures recommendations de film ?")