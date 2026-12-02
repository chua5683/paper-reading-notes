---
title: "SPLADE v2: Sparse Lexical and Expansion Model for Information Retrieval"
authors: ["Thibault Formal", "Carlos Lassance", "Benjamin Piwowarski", "Stéphane Clinchant"]
year: 2021
venue: "arXiv / SIGIR 2021–2022 (Naver Labs Europe)"
url: "https://arxiv.org/abs/2109.10086"
topic: "09-search-and-ranking"
reading_list: ["recsys-and-search-ranking"]
status: "to-read"
tags: ["search", "splade", "sparse-retrieval", "lexical-expansion", "inverted-index", "hybrid-search"]
---

# SPLADE v2: Sparse Lexical and Expansion Model for Information Retrieval

> **Paper:** [arXiv:2109.10086](https://arxiv.org/abs/2109.10086) | **Authors:** Thibault Formal, Carlos Lassance, Benjamin Piwowarski, Stéphane Clinchant (Naver Labs Europe, 2021; extended in SPLADE++ SIGIR 2022)

## 📌 Executive Summary
Dense bi-encoders ([DPR](./02_DPR-Dense-Passage-Retrieval-2020.md)) capture semantics well but struggle with exact-match out-of-domain terms (product SKUs, rare names, acronyms) and require heavy vector indexes. **SPLADE v2** delivers the best of both worlds: it uses a BERT Masked Language Modeling (MLM) head to project documents and queries into **highly sparse, non-negative vocabulary-sized vectors**—performing neural **term weighting + semantic synonym expansion** while running directly on classic **inverted indexes** (Lucene/Elasticsearch/OpenSearch/Qdrant sparse)!

---

## 💡 Key Ideas & Core Contributions
* **Learned Sparse Representation via MLM Head:** For every vocabulary token $j \in V$, SPLADE computes its importance weight across input tokens $i \in t$ using log-saturated ReLU max-pooling over the MLM logits $w_{ij}$:
  $$w_j = \max_{i \in t} \log\left(1 + \text{ReLU}(w_{ij})\right)$$
  Because the MLM head predicts *related* tokens as well as tokens literally present in the text, a document mentioning *"iPhone battery replacement"* automatically gets positive sparse weights on *"Apple"*, *"repair"*, *"smartphone"*—solving vocabulary mismatch!
* **FLOPS Sparsity Regularization:** Adds a differentiable FLOPS regularizer minimizing expected posting-list overlap across batch documents—directly optimizing **actual inverted-index query latency** rather than just raw non-zero count!
* **Cross-Encoder Distillation + Hard Negatives (SPLADE++):** Distilling soft relevance margins from a heavy cross-encoder (MarginMSE loss) pushed SPLADE v2 / SPLADE++ to **outperform dense retrievers on out-of-domain zero-shot BEIR benchmarks**!

---

## 🔗 Why It Matters Today
Learned sparse retrieval (SPLADE, BGE-M3 sparse, Elasticsearch ELSER) is now a cornerstone of **modern hybrid search & e-commerce retrieval**, pairing naturally with dense embeddings to get rock-solid exact-match recall *and* zero-shot domain robustness without fragile manual synonym dictionaries!

---

## ⛓️ Connections & Further Reading
* **Dense & Multi-Vector Counterparts:** [DPR](./02_DPR-Dense-Passage-Retrieval-2020.md), [ColBERTv2](./04_ColBERTv2-Late-Interaction-2022.md)
* **LLM Rerankers Consuming SPLADE Candidates:** [RankGPT & RankZephyr](./06_RankGPT-and-RankZephyr-LLM-Reranking-2023.md), [Rank1](./07_Rank1-Test-Time-Compute-Reranking-2025.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * How does SPLADE's FLOPS regularizer differ from simple L1 regularization in preventing "hub" vocabulary tokens from slowing down inverted index traversal?
* **Personal Insights:**
  * _(Add your notes here after reading)_
