This projet consists of testing different Rag technics on French Code Civil 

RAG methods:

1. Naive Rag or Vanilla Rag:
    The Code Civil is split in chunks with an overlap
    For a question on the Civil Code assimilated to a vector
    We retrieve for the n-closest CODE CIVIL articles to the question
    The results are sent as a context into an anthropic agent.

3. Re-ranker
    We retrieve 40 article candidates
    A second model (BAAI/bge-reranker-v2-m3, multilingual), reads again each pair question/article and keeps the 8 best.
