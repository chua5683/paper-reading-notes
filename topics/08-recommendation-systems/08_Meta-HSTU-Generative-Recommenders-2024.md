---
title: "Actions Speak Louder than Words: Trillion-Parameter Sequential Transducers for Generative Recommendations"
authors: ["Jiaqi Zhai", "Lucy Liao", "Xing Liu", "Yueming Wang", "Rui Li", "Xuan Cao", "Leon Gao", "Zhaojie Gong", "Fangda Gu", "Michael He", "Yinghai Lu", "Yu Shi"]
year: 2024
venue: "ICML 2024 (Oral)"
url: "https://arxiv.org/abs/2402.17152"
topic: "08-recommendation-systems"
reading_list: ["recsys-and-search-ranking"]
status: "to-read"
tags: ["recsys", "hstu", "meta", "generative-recommenders", "scaling-laws", "trillion-parameter"]
---

# Actions Speak Louder than Words: Trillion-Parameter Sequential Transducers for Generative Recommendations (Meta HSTU)

> **Paper:** [arXiv:2402.17152](https://arxiv.org/abs/2402.17152) | **Code:** [facebookresearch/generative-recommenders](https://github.com/facebookresearch/generative-recommenders) | **Authors:** Jiaqi Zhai et al. (Meta AI, ICML 2024)

## 📌 Executive Summary
Widely viewed as the **"GPT-3 / Scaling Laws moment" for Recommendation Systems**. Meta reformulates industrial recommendation (both retrieval and ranking) as **sequential transduction** over unified user-action streams—eliminating thousands of hand-crafted DLRM features—and introduces **HSTU (Hierarchical Sequential Transduction Unit)**, scaling Generative Recommenders (GRs) up to **1.5 trillion parameters**. Crucially, Meta proves that GR quality follows **smooth LLM-style power-law scaling over 3 orders of magnitude in compute**, delivering a massive **+12.4% online metric lift** across multi-billion-user Meta production surfaces!

---

## 💡 Key Ideas & Core Contributions
* **Unified Feature Space as a Sequence:** Replaces heterogeneous DLRM sparse/dense feature tables with a single interleaved chronological sequence of `(item, action_type, timestamp)` tokens—turning both **retrieval** and **ranking** into sequential transduction tasks!
* **HSTU Architecture (Why Standard Transformers Fall Short in RecSys):**
  * Replaces softmax attention with **pointwise aggregated attention** (`SiLU(Q K^T + r_{pos, time}) V / n`)—because in RecSys, absolute *intensity* of user preference (similar to [DIN](./03_DIN-Deep-Interest-Network-2018.md)) matters, whereas softmax forces weights to sum to 1!
  * Fuses query/key/value/gate projections with lightweight pointwise gating (`U(X) ⊙ Norm(Attn)`) and removes heavy FFN sublayers, cutting memory bandwidth.
  * Introduces **Stochastic Length (SL)** and **M-FALCON** (Microbatched Fast Attention Leveraging Caching for Online Ranking) to amortize user-history computation across thousands of candidate items!
* **5.3x–15.2x Faster Than FlashAttention-2:** At sequence length 8,192 on RecSys workloads, HSTU dramatically outperforms standard Transformers while improving NDCG by up to **65.8%** on public benchmarks.
* **First Power-Law Scaling Laws in RecSys:** Scaling GRs up to **1.5 trillion parameters** demonstrates predictable power-law loss improvement with training compute—showing RecSys can finally ride the same scaling curve as LLMs!

---

## 🔗 Why It Matters Today
HSTU sparked an industry-wide race (across Meta, ByteDance, Kuaishou, Pinterest, Netflix, Google) to replace legacy DLRM architectures with **scalable sequential/generative foundation models** where extra GPU compute predictably buys better personalization.

---

## ⛓️ Connections & Further Reading
* **LLM Scaling Inspiration:** [Scaling Laws for Neural Language Models](../06-scaling-systems-and-llms/02_Scaling-Laws-for-Neural-Language-Models-2020.md), [Attention Is All You Need](../03-attention-and-transformers/02_Attention-Is-All-You-Need-2017.md)
* **Sibling Meta Scaling Law Paper (ICML 2024):** [Meta Wukong (2024)](./09_Meta-Wukong-Scaling-Law-2024.md)
* **Generative RecSys Peers:** [Google TIGER (2023)](./07_TIGER-Generative-Retrieval-2023.md), [Kuaishou OneRec (2025)](./10_Kuaishou-OneRec-2025.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * Why does replacing softmax with SiLU pointwise attention help non-stationary RecSys vocabularies so strongly?
  * How does M-FALCON amortize the quadratic attention cost over a user's long history when scoring 1,000+ candidates in real time?
* **Personal Insights:**
  * _(Add your notes here after reading)_
