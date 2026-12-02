---
title: "Recommender Systems with Generative Retrieval (TIGER)"
authors: ["Shashank Rajput", "Nikhil Mehta", "Anima Singh", "Raghunandan H. Keshavan", "Trung Vu", "Lukasz Heldt", "Lichan Hong", "Yi Tay", "Vinh Q. Tran", "Jonah Samost", "Maciej Kula", "Ed H. Chi", "Maheswaran Sathiamoorthy"]
year: 2023
venue: "NeurIPS 2023"
url: "https://arxiv.org/abs/2305.05065"
topic: "08-recommendation-systems"
reading_list: ["recsys-and-search-ranking"]
status: "to-read"
tags: ["recsys", "tiger", "generative-retrieval", "semantic-ids", "rq-vae", "google"]
---

# Recommender Systems with Generative Retrieval (TIGER)

> **Paper:** [arXiv:2305.05065](https://arxiv.org/abs/2305.05065) | **Authors:** Shashank Rajput, Nikhil Mehta, Yi Tay, Ed H. Chi et al. (Google, NeurIPS 2023)

## 📌 Executive Summary
**TIGER** (*Transformer Index for GEnerative Recommenders*) ignited the modern **Generative Recommendation** wave. Instead of maintaining an atomic ID embedding table of millions of items and running dual-encoder ANN search, TIGER quantizes each item's content embedding into a short, hierarchical tuple of discrete tokens called a **Semantic ID** (via **RQ-VAE**), then trains a sequence-to-sequence Transformer to **autoregressively generate** the Semantic ID of the next recommended item via beam search!

---

## 💡 Key Ideas & Core Contributions
* **Semantic IDs via Residual-Quantized VAE (RQ-VAE):**
  * Encodes an item's text/multimodal metadata into a dense vector, then quantizes it hierarchically across $m$ codebook levels (e.g., 4 codewords like `(12, 43, 108, 2)`): level 1 captures coarse category, level 2 sub-category, down to fine-grained item attributes (with a final collision-disambiguation token).
  * Semantically similar items automatically share prefixes—enabling **knowledge transfer across items** and natural **cold-start generalization** to brand-new items with zero interaction history!
* **End-to-End Generative Retrieval:** Given a user's sequence of historical Semantic IDs, a T5-style Transformer autoregressively generates the next item's Semantic ID tokens directly—completely replacing external vector indices (Faiss/ScaNN) with the Transformer's own weights!
* **Built-In Diversity & Controllability:** Temperature sampling during Semantic ID decoding lets the system smoothly control exploration/diversity (e.g., sampling at codebook level 1 varies broad categories, while sampling at level 3 varies similar items).

---

## 🔗 Why It Matters Today
**Semantic IDs (RQ-VAE / RQ-KMeans)** have become the foundational tokenization layer for virtually every modern generative RecSys system—directly powering YouTube's production generative retrieval, [Kuaishou's OneRec (2025)](./10_Kuaishou-OneRec-2025.md), Pinterest's `PinRec`, and LLM-native recommenders!

---

## ⛓️ Connections & Further Reading
* **Search Counterpart (Same Google Lineage):** [DSI: Differentiable Search Index](../09-search-and-ranking/05_DSI-Differentiable-Search-Index-2022.md)
* **Production Evolution (2024–2025):** [Kuaishou OneRec (2025)](./10_Kuaishou-OneRec-2025.md), [Meta HSTU (2024)](./08_Meta-HSTU-Generative-Recommenders-2024.md)
* **Compression / Quantization Parallel:** [Perceptual Compression](../../concepts/Perceptual-Compression.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * How does RQ-VAE codebook collapse happen during Semantic ID training, and how do k-means initialization / Sinkhorn / RQ-KMeans fix it?
* **Personal Insights:**
  * _(Add your notes here after reading)_
