---
title: "OneRec: Unifying Retrieve and Rank with Generative Recommender and Iterative Preference Alignment"
authors: ["Jiaxin Deng", "Shiyao Wang", "Kuo Cai", "Lejian Ren", "Qigen Hu", "Weifeng Ding", "Qiang Luo", "Guorui Zhou"]
year: 2025
venue: "arXiv / Kuaishou Technical Report (2025)"
url: "https://arxiv.org/abs/2502.18965"
topic: "08-recommendation-systems"
reading_list: ["recsys-and-search-ranking"]
status: "to-read"
tags: ["recsys", "onerec", "kuaishou", "generative-recommendation", "moe", "dpo", "end-to-end"]
---

# OneRec: Unifying Retrieve and Rank with Generative Recommender and Iterative Preference Alignment

> **Papers:** [OneRec (arXiv:2502.18965)](https://arxiv.org/abs/2502.18965) & [OneRec Technical Report (arXiv:2506.13695)](https://arxiv.org/abs/2506.13695) | **Authors:** Jiaxin Deng, Shiyao Wang, Guorui Zhou et al. (Kuaishou, 2025)

## 📌 Executive Summary
One of the most talked-about industrial RecSys breakthroughs of 2025. Led by Guorui Zhou (first author of [DIN](./03_DIN-Deep-Interest-Network-2018.md)), Kuaishou's **OneRec** actually **collapses the entire fragmented multi-stage cascade** (Retrieval $\to$ Pre-Ranking $\to$ Ranking $\to$ Re-Ranking) into a **single unified end-to-end generative recommender** deployed live at massive short-video QPS! Combining **balanced Semantic IDs**, a **sparse Mixture-of-Experts (MoE) encoder–decoder**, **session-wise generation**, and **Iterative Preference Alignment (DPO)**, OneRec beat the legacy multi-stage stack on watch-time while slashing compute/OPEX!

---

## 💡 Key Ideas & Core Contributions
* **Replacing the Multi-Stage Cascade End-to-End:** Traditional cascades suffer from objective mismatch across stages and massive engineering/serving overhead. OneRec directly generates an entire coherent **session** (list of videos) in one unified Transformer pass.
* **Balanced Semantic Tokenization (Balanced K-Means / RQ):** Maps multimodal + collaborative video representations into hierarchical Semantic IDs while explicitly enforcing balanced cluster utilization (preventing codebook collapse on long-tail short videos).
* **Sparse MoE Encoder–Decoder Architecture:** Encodes rich user static + short-term + long-term behavior sequences in the encoder, then scales decoder capacity via **Mixture-of-Experts (MoE)** to keep serving FLOPs low enough for real-time video feeds.
* **Iterative Preference Alignment (IPA / DPO for RecSys):** Standard next-item likelihood (SFT) mimics historical exposure logs rather than maximizing multi-objective business value (watch-time, likes, follows, low skips). OneRec introduces a **Reward Model (P-Score)** that scores generated candidate sessions and iteratively constructs chosen/rejected pairs for **Direct Preference Optimization (DPO)**—aligning generative RecSys just like post-training aligns LLMs!
* **Live Production Impact:** Deployed on Kuaishou and Kuaishou Lite main feeds, delivering meaningful watch-time and app-stay-time gains at dramatically lower operational cost than the multi-stage pipeline.

---

## 🔗 Why It Matters Today
OneRec closes the loop between **LLM post-training (Pre-train $\to$ MoE $\to$ Reward Model $\to$ DPO/RL)** and **industrial recommendation systems**. It demonstrates that end-to-end generative recommendation is no longer an academic prototype—it can beat mature 4-stage industrial stacks in live production!

---

## ⛓️ Connections & Further Reading
* **Foundational Predecessors:** [Google TIGER (2023)](./07_TIGER-Generative-Retrieval-2023.md), [Meta HSTU (2024)](./08_Meta-HSTU-Generative-Recommenders-2024.md), [Alibaba DIN (2018)](./03_DIN-Deep-Interest-Network-2018.md)
* **Classic Funnel It Replaces:** [YouTube DNN (2016)](./01_YouTube-DNN-2016.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * How does OneRec's session-wise generation + reward-model DPO solve the "single exposure per request" counterfactual problem in RecSys?
* **Personal Insights:**
  * _(Add your notes here after reading)_
