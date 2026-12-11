Rag application to be tested on French Code Civil 

Test different Rag methods:

1. Naive Rag or Vanilla Rag:
    The "Code Civil" is split in chunks with an overlap
    For a question on the Civil Code, the question is assimilated to a vector
    and we look for the n closest articles to that question inside the chroma collection

2. Re-ranker
    We retrieve 30-50 article candidates and a second model (BAAI/bge-reranker-v2-m3, multilingual), reads again each pair question/article and keeps the 8 best.
