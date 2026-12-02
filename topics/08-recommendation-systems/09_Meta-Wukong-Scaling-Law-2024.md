---
title: "Wukong: Towards a Scaling Law for Large-Scale Recommendation"
authors: ["Buyun Zhang", "Liang Luo", "Yuxin Chen", "Jade Nie", "Xi Liu", "Daifeng Guo", "Yanli Zhao", "Shen Li", "Yuchen Hao", "Yantao Yao", "Guna Lakshminarayanan", "Ellie Dingqiao Wen", "Jongsoo Park", "Maxim Naumov", "Wenlin Chen"]
year: 2024
venue: "ICML 2024"
url: "https://arxiv.org/abs/2403.02545"
topic: "08-recommendation-systems"
reading_list: ["recsys-and-search-ranking"]
status: "to-read"
tags: ["recsys", "wukong", "meta", "scaling-laws", "dlrm", "factorization-machines", "feature-interaction"]
---

# Wukong: Towards a Scaling Law for Large-Scale Recommendation

> **Paper:** [arXiv:2403.02545](https://arxiv.org/abs/2403.02545) | **Authors:** Buyun Zhang, Liang Luo, Maxim Naumov, Wenlin Chen et al. (Meta AI, ICML 2024)

## 📌 Executive Summary
Published alongside [Meta HSTU](./08_Meta-HSTU-Generative-Recommenders-2024.md) at ICML 2024, **Wukong** solves the *other* half of the RecSys scaling puzzle: **dense feature-interaction ranking (DLRM)**. Historically, scaling up classical DLRMs meant ballooning sparse embedding tables (hitting HBM memory walls with diminishing returns) because standard MLPs and cross networks saturated quickly. Wukong introduces a clean, stackable **Factorization Machine + Linear Compression** architecture that captures arbitrary-order feature interactions and obeys a smooth **dense scaling law across 100+ GFLOPs/example**!

---

## 💡 Key Ideas & Core Contributions
* **Why Legacy DLRMs Don't Scale:** Standard DLRMs spend almost all memory on sparse embedding lookups and rely on shallow dot-product/MLP interaction heads, which saturate quickly when adding layers or width.
* **Stacked Factorization Machine Blocks (FMB + LCB):** Each Wukong layer runs two parallel branches on embedding tokens:
  1. **Factorization Machine Block (FMB):** Computes pairwise dot-product interactions efficiently using a low-rank projection ($X^T (X Y)$ reduces $O(n^2)$ down to $O(n k)$!), followed by LayerNorm and MLP.
  2. **Linear Compression Block (LCB):** Linearly recombines embeddings to preserve lower-order signals across depth.
  * Stacking $L$ Wukong layers naturally captures feature interactions up to **exponentially high order $2^L$**!
* **Synergistic Scaling Strategy:** Rather than blindly scaling one dimension, Wukong scales depth $L$, token count, rank $k$, and MLP width jointly—unlocking continuous log-loss / AUC gains across two orders of magnitude of FLOPs on billion-to-trillion-example industrial datasets!
* **High Hardware Utilization:** Shifting capacity from memory-bandwidth-bound sparse embedding tables to compute-dense matrix multiplications dramatically boosts GPU/accelerator utilization.

---

## 🔗 Why It Matters Today
Together, **HSTU** (scaling *sequential user histories*) and **Wukong** (scaling *high-order tabular/dense feature interactions*) represent Meta's twin pillars for bringing **LLM-grade compute scaling laws** into production ads and feed ranking.

---

## ⛓️ Connections & Further Reading
* **Feature-Crossing Lineage:** [Wide & Deep / DCN V2](./02_Wide-and-Deep-2016.md)
* **Sibling Meta Scaling Paper:** [Meta HSTU (2024)](./08_Meta-HSTU-Generative-Recommenders-2024.md)
* **LLM Scaling Law Reference:** [Scaling Laws for Neural Language Models](../06-scaling-systems-and-llms/02_Scaling-Laws-for-Neural-Language-Models-2020.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * How does Wukong's low-rank Factorization Machine block compare computationally and expressively to DCN-V2 cross layers and Transformer self-attention over feature tokens?
* **Personal Insights:**
  * _(Add your notes here after reading)_
