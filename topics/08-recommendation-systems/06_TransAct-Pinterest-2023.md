---
title: "TransAct: Transformer-based Realtime User Action Model for Recommendation at Pinterest"
authors: ["Xue Xia", "Pong Eksombatchai", "Nikil Pancha", "Dhruvil Deven Badani", "Po-Wei Wang", "Neng Gu", "Saurabh Vishwas Joshi", "Nazannin Farahpour", "Zhiyuan Zhang", "Andrew Zhai"]
year: 2023
venue: "KDD 2023"
url: "https://arxiv.org/abs/2306.00248"
topic: "08-recommendation-systems"
reading_list: ["recsys-and-search-ranking"]
status: "to-read"
tags: ["recsys", "pinterest", "transact", "pinnerformer", "real-time", "sequential-recommendation"]
---

# TransAct: Transformer-based Realtime User Action Model for Recommendation at Pinterest

> **Paper:** [arXiv:2306.00248](https://arxiv.org/abs/2306.00248) | **Authors:** Xue Xia, Pong Eksombatchai, Andrew Zhai et al. (Pinterest, KDD 2023) | **Lineage:** *PinnerFormer* (KDD 2022) $\to$ *TransAct* (KDD 2023) $\to$ *TransAct V2 / PinFM* (2025)

## 📌 Executive Summary
Industrial rankers face a classic real-time vs. long-term dilemma: batch user embeddings (like Pinterest's **PinnerFormer**, KDD 2022) capture months of taste cheaply offline but lag behind what the user clicked 10 seconds ago, while running a giant Transformer over lifelong histories online blows up serving latency. **TransAct** introduces a clean hybrid architecture: feeding a user's **real-time recent action sequence** + candidate pin into a lightweight Transformer directly inside the ranker while fusing it with offline batch **PinnerFormer** long-term embeddings!

---

## 💡 Key Ideas & Core Contributions
* **Hybrid Short-Term + Long-Term Architecture:**
  * *Offline Long-Term (PinnerFormer):* Batch-computed daily Transformer embedding trained with a **dense all-action loss** predicting long-term future engagement (saves/clicks over the next 14 days).
  * *Online Real-Time (TransAct):* Concatenates the candidate pin embedding with every token of the user's most recent 100 actions (including action type: click, repin, hide, long-click), runs a custom Transformer encoder with **random time-window masking** (preventing over-fixation on the single last click / "rabbit hole" effect!), and pools outputs via max-pooling + top-$K$ recent slices.
* **Latency-Conscious Serving:** Uses **Action Sequence Deduplication** (computing sequence features once per user request instead of repeating across hundreds of candidate pins), **FP16 quantization**, and custom CUDA/TensorRT fusion to meet strict Homefeed latency budgets.
* **Evolution to TransAct V2 & PinFM (2025–2026):** Pinterest subsequently scaled TransAct V2 to handle **$O(10^4)$ lifelong user actions** (using two-stage search + attention) and built billion-scale user foundation models (**PinFM** / **PinRec**) unifying downstream ranking surfaces!

---

## 🔗 Why It Matters Today
TransAct is one of the best practical blueprints for **deploying real-time Transformers inside strict-latency production rankers**—showing exactly how to fuse real-time behavioral signals, negative feedback ("hides"), and offline long-term embeddings without creating filter bubbles or blowing up GPU cost.

---

## ⛓️ Connections & Further Reading
* **Attention Predecessors:** [DIN: Deep Interest Network](./03_DIN-Deep-Interest-Network-2018.md), [SASRec](./04_SASRec-2018.md)
* **Real-Time & Foundation RecSys Peers:** [ByteDance Monolith](./05_Monolith-ByteDance-2022.md), [Meta HSTU (2024)](./08_Meta-HSTU-Generative-Recommenders-2024.md), [Netflix Foundation Model & Industry Blogs](./11_Industry-Blogs-RecSys-2024-2025.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * How does Pinterest's "random time-window masking" prevent the Homefeed from collapsing into a repetitive single-topic rabbit hole after one click?
* **Personal Insights:**
  * _(Add your notes here after reading)_
