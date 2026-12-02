---
title: "Wide & Deep Learning for Recommender Systems"
authors: ["Heng-Tze Cheng", "Levent Koc", "Jeremiah Harmsen", "Tal Shaked", "Tushar Chandra", "Hrishi Aradhye", "Glen Anderson", "Greg Corrado", "Wei Chai", "Mustafa Ispir", "Rohan Anil", "Zakaria Haque", "Lichan Hong", "Vihan Jain", "Xiaobing Liu", "Hemal Shah"]
year: 2016
venue: "DLRS @ RecSys 2016"
url: "https://arxiv.org/abs/1606.07792"
topic: "08-recommendation-systems"
reading_list: ["recsys-and-search-ranking"]
status: "to-read"
tags: ["recsys", "wide-and-deep", "feature-crossing", "dcn-v2", "ranking", "google"]
---

# Wide & Deep Learning for Recommender Systems

> **Paper:** [arXiv:1606.07792](https://arxiv.org/abs/1606.07792) | **Authors:** Heng-Tze Cheng et al. (Google, 2016) | **Key Follow-Up:** *DCN V2* ([arXiv:2008.13535](https://arxiv.org/abs/2008.13535), WWW 2021)

## 📌 Executive Summary
Deployed on Google Play's app store, **Wide & Deep** crystallized the central tension in ranking models: **memorization** (learning exact high-precision co-occurrence rules like `installed=Netflix ∧ impression=Hulu`) versus **generalization** (exploring unseen feature combinations via dense low-dimensional embeddings). Jointly training a linear "wide" branch and an embedding-MLP "deep" branch in one objective became the foundational template for modern industrial CTR/ranking models (DeepFM, DLRM, DCN-V2, Wukong).

---

## 💡 Key Ideas & Core Contributions
* **Joint Memorization + Generalization:** Combines logits from both branches before a single sigmoid loss:
  $$P(Y=1 \mid \mathbf{x}) = \sigma\left(\mathbf{w}_{\text{wide}}^T [\mathbf{x}, \phi(\mathbf{x})] + \mathbf{w}_{\text{deep}}^T a^{(l_f)} + b\right)$$
  * **Wide Component:** Generalized linear model over raw sparse features + manual cross-product transformations $\phi(\mathbf{x})$, optimized with FTRL-Proximal (L1 sparsity).
  * **Deep Component:** Dense embeddings concatenated with continuous features passed through ReLU MLP layers, optimized with AdaGrad.
* **Joint Training vs. Ensembling:** Unlike an ensemble of separately trained models, joint backprop lets the wide branch focus purely on memorizing exceptions while the deep branch handles general patterns.
* **Modern Evolution — DCN V2 (Wang et al., WWW 2021, [arXiv:2008.13535](https://arxiv.org/abs/2008.13535)):** Eliminated manual cross-feature engineering by replacing the wide branch with explicit polynomial **Cross Layers** ($\mathbf{x}_{l+1} = \mathbf{x}_0 \odot (W_l \mathbf{x}_l + \mathbf{b}_l) + \mathbf{x}_l$) using low-rank Mixture-of-Experts decompositions—becoming Google's default production ranking backbone!

---

## 🔗 Why It Matters Today
Wide & Deep $\to$ DeepFM $\to$ DLRM $\to$ DCN-V2 $\to$ [Meta Wukong (2024)](./09_Meta-Wukong-Scaling-Law-2024.md) forms the direct evolutionary spine of **feature-interaction ranking models** across ads, e-commerce, and feed ranking. Even as sequence transformers grow dominant, explicit high-order feature-crossing layers remain vital for tabular/contextual signals.

---

## ⛓️ Connections & Further Reading
* **Scaling Feature Interactions to Modern Laws:** [Meta Wukong (2024)](./09_Meta-Wukong-Scaling-Law-2024.md)
* **Companion Google Blueprint:** [YouTube DNN (2016)](./01_YouTube-DNN-2016.md)
* **Search Ranking Parallel:** [Airbnb & DoorDash Search Ranking](../09-search-and-ranking/08_Industry-Search-Ranking-Airbnb-DoorDash-Blogs.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * Why do standard ReLU MLPs struggle to approximate simple multiplicative feature crosses ($x_i \cdot x_j$) efficiently compared to DCN-V2 or Factorization Machine layers?
* **Personal Insights:**
  * _(Add your notes here after reading)_
