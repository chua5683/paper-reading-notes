---
title: "Dense Passage Retrieval for Open-Domain Question Answering"
authors: ["Vladimir Karpukhin", "Barlas Oğuz", "Sewon Min", "Patrick Lewis", "Ledell Wu", "Sergey Edunov", "Danqi Chen", "Wen-tau Yih"]
year: 2020
venue: "EMNLP 2020"
url: "https://arxiv.org/abs/2004.04906"
topic: "09-search-and-ranking"
reading_list: ["recsys-and-search-ranking"]
status: "to-read"
tags: ["search", "dpr", "dense-retrieval", "bi-encoder", "contrastive-learning", "rag"]
---

# Dense Passage Retrieval for Open-Domain Question Answering (DPR)

> **Paper:** [arXiv:2004.04906](https://arxiv.org/abs/2004.04906) | **Authors:** Vladimir Karpukhin, Danqi Chen, Wen-tau Yih et al. (Meta AI, EMNLP 2020)

## 📌 Executive Summary
**DPR** proved that a simple **dual-encoder (bi-encoder)** neural retriever—trained with contrastive learning and **in-batch + BM25 hard negatives**—can decisively beat classic lexical BM25 on open-domain retrieval (by +9% to +19% top-20 accuracy on Wikipedia QA) while indexing 21M passages cleanly in a vector database (FAISS). It laid the exact foundation for modern **vector search, embedding models (E5, BGE, Contriever), and Retrieval-Augmented Generation (RAG)**.

---

## 💡 Key Ideas & Core Contributions
* **Dual-Encoder (Bi-Encoder) Architecture:** Encodes queries $E_Q(q)$ and passages $E_P(p)$ independently using BERT, scoring relevance by simple inner product $\text{sim}(q, p) = E_Q(q)^T E_P(p)$—allowing all document vectors to be pre-computed offline and searched in milliseconds via ANN (HNSW / IVF-PQ)!
* **Contrastive Objective with Smart Negatives:** Minimizes negative log-likelihood of the positive passage $p_i^+$ among negatives:
  $$\mathcal{L}(q_i, p_i^+, \{p_{i,j}^-\}) = -\log \frac{e^{\text{sim}(q_i, p_i^+)}}{e^{\text{sim}(q_i, p_i^+)} + \sum_j e^{\text{sim}(q_i, p_{i,j}^-)}}$$
  The secret sauce isn't the architecture—it's **combining in-batch negatives** (free compute reuse!) with **BM25 hard negatives** (passages that share many query keywords but *don't* contain the answer), forcing the encoder to learn true semantics rather than superficial word overlap!
* **Hybrid Retrieval Synergy:** Combining DPR scores with BM25 scores outperformed either alone—anticipating today's standard **hybrid search (BM25 + dense + RRF)** stack.

---

## 🔗 Why It Matters Today
Every modern embedding-based search engine and RAG pipeline descends directly from DPR's bi-encoder + hard-negative contrastive recipe. Its main weakness—compressing a long passage into a *single* vector, losing exact-match precision for rare entities/SKUs—directly motivated [SPLADE v2](./03_SPLADE-v2-Sparse-Neural-Retrieval-2021.md) and [ColBERTv2](./04_ColBERTv2-Late-Interaction-2022.md).

---

## ⛓️ Connections & Further Reading
* **Solving Single-Vector Bottlenecks:** [SPLADE v2 (Learned Sparse)](./03_SPLADE-v2-Sparse-Neural-Retrieval-2021.md), [ColBERTv2 (Late Interaction)](./04_ColBERTv2-Late-Interaction-2022.md)
* **RecSys Dual-Encoder Cousin:** [YouTube DNN (2016)](../08-recommendation-systems/01_YouTube-DNN-2016.md)
* **Downstream Reranking:** [RankGPT & RankZephyr](./06_RankGPT-and-RankZephyr-LLM-Reranking-2023.md), [Rank1](./07_Rank1-Test-Time-Compute-Reranking-2025.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * Why do "false negatives" inside BM25 hard negatives hurt dense retriever training, and how do later models (ANCE, RocketQA, ColBERTv2) denoise them with cross-encoder distillation?
* **Personal Insights:**
  * _(Add your notes here after reading)_
