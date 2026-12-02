---
title: "Self-Attentive Sequential Recommendation"
authors: ["Wang-Cheng Kang", "Julian McAuley"]
year: 2018
venue: "ICDM 2018"
url: "https://arxiv.org/abs/1808.09781"
topic: "09-recommendation-systems"
reading_list: ["recsys-and-search-ranking"]
status: "to-read"
tags: ["recsys", "sasrec", "sequential-recommendation", "transformer", "self-attention"]
---

# Self-Attentive Sequential Recommendation (SASRec)

> **Paper:** [arXiv:1808.09781](https://arxiv.org/abs/1808.09781) | **Authors:** Wang-Cheng Kang, Julian McAuley (UC San Diego, 2018)

## 📌 Executive Summary
**SASRec** brought the causal decoder-only Transformer directly into sequential recommendation—bridging the classic trade-off between **Markov Chains** (great on sparse datasets using the last 1–2 items) and **RNNs** (great on dense datasets capturing long-range semantics, but slow and hard to train). Using unidirectional self-attention over a user's chronological item sequence, SASRec automatically adapts how far back in history to attend, beating CNN/RNN baselines while running ~10x faster!

---

## 💡 Key Ideas & Core Contributions
* **Causal Self-Attention for User Histories:** Embeds the user's last $n$ interacted items plus learned positional embeddings, applies stacked causal Multi-Head Self-Attention + point-wise FFN blocks with residual connections and LayerNorm, and predicts the next item at every time step via inner product with item embeddings.
* **Adaptive Receptive Field:** Attention weight visualizations prove that SASRec behaves like a short-range Markov chain on sparse e-commerce data while attending far back across long histories on dense movie/media datasets!
* **Shared Input/Output Item Embeddings:** Ties the input item embedding matrix with the output prediction matrix to prevent overfitting and shrink memory footprint.
* **Foundation for Modern Benchmarks:** Remains the #1 standard academic baseline for sequential recommendation—and directly inspired industrial Transformer recommenders like BERT4Rec, PinnerFormer, TransAct, and HSTU.

---

## 🔗 Why It Matters Today
SASRec showed that **a user's interaction history is a language**, and causal next-item prediction is structurally identical to causal next-token prediction in GPT! Every recent breakthrough in **Foundation Models for RecSys** ([Meta HSTU](./Meta-HSTU-Generative-Recommenders-2024.md), [TIGER](./TIGER-Generative-Retrieval-2023.md), [Netflix Foundation Model](./Industry-Blogs-RecSys-2024-2025.md)) directly descends from SASRec.

---

## ⛓️ Connections & Further Reading
* **Architectural Origin:** [Attention Is All You Need](../03-attention-and-transformers/Attention-Is-All-You-Need-2017.md)
* **Direct Industrial Successors:** [Pinterest TransAct (2023)](./TransAct-Pinterest-2023.md), [Meta HSTU (2024)](./Meta-HSTU-Generative-Recommenders-2024.md), [Google TIGER (2023)](./TIGER-Generative-Retrieval-2023.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * Why does SASRec trained with standard binary cross-entropy (1 negative per positive) underperform newer cross-entropy / InfoNCE sampled-softmax training (as shown in gSASRec / HSTU)?
* **Personal Insights:**
  * _(Add your notes here after reading)_
