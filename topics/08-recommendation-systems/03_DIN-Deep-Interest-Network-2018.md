---
title: "Deep Interest Network for Click-Through Rate Prediction"
authors: ["Guorui Zhou", "Xiaoqiang Zhu", "Chenru Song", "Ying Fan", "Han Zhu", "Kuang Yu", "Yang Li", "Yiqun Yan", "Junqi Jin", "Han Li", "Kun Gai"]
year: 2018
venue: "KDD 2018"
url: "https://arxiv.org/abs/1706.06978"
topic: "08-recommendation-systems"
reading_list: ["recsys-and-search-ranking"]
status: "to-read"
tags: ["recsys", "din", "target-attention", "ctr", "user-behavior-sequence", "alibaba"]
---

# Deep Interest Network for Click-Through Rate Prediction (DIN)

> **Paper:** [arXiv:1706.06978](https://arxiv.org/abs/1706.06978) | **Authors:** Guorui Zhou et al. (Alibaba Group, 2018)

## 📌 Executive Summary
Before DIN, deep ranking models compressed a user's entire click/purchase history into a **single fixed-length vector** (via sum/mean pooling)—causing a severe bottleneck whenever a user had diverse interests (e.g., running shoes, baby formula, and mechanical keyboards). Alibaba's **Deep Interest Network (DIN)** introduced **target attention (local activation)**: dynamically attending to only the historical behaviors relevant to the specific *candidate item* being scored!

---

## 💡 Key Ideas & Core Contributions
* **Candidate-Adaptive User Representation (Target Attention):** Rather than a static user vector, DIN computes a candidate-specific user representation $\mathbf{v}_U(A)$ conditioned on candidate ad $\mathbf{v}_A$:
  $$\mathbf{v}_U(A) = \sum_{j=1}^{H} a(\mathbf{e}_j, \mathbf{v}_A)\,\mathbf{e}_j$$
  where the local activation unit $a(\mathbf{e}_j, \mathbf{v}_A)$ takes $[\mathbf{e}_j, \mathbf{v}_A, \mathbf{e}_j - \mathbf{v}_A, \mathbf{e}_j \odot \mathbf{v}_A]$ through an MLP. Notably, DIN **omits softmax normalization** so the *intensity* (how many times a user engaged with a related category) is preserved!
* **Mini-Batch Aware Regularization:** Applying standard L2 weight decay to billions of sparse ID embeddings on every step is prohibitively slow; DIN regularizes only embeddings appearing in the current mini-batch, scaled inversely by feature frequency.
* **Dice Activation Function:** Data-adaptive generalization of PReLU that shifts its rectification threshold using batch mean and variance.
* **GAUC (Group AUC) Metric:** Popularized user-weighted Group AUC as a far better offline proxy for online CTR/RPM gains than global AUC.

---

## 🔗 Why It Matters Today
Target attention over user behavior histories is now universal in production RecSys—directly inspiring Alibaba's **DIEN / SIM / TWIN** (lifelong sequence retrieval + target attention), Pinterest's **[TransAct](./06_TransAct-Pinterest-2023.md)**, and modern **cross-attention / Transformer ranking architectures**.

---

## ⛓️ Connections & Further Reading
* **Attention Roots:** [Bahdanau Attention](../03-attention-and-transformers/01_Bahdanau-Attention-NMT-2014.md), [Attention Is All You Need](../03-attention-and-transformers/02_Attention-Is-All-You-Need-2017.md)
* **Sequential & Lifelong Evolutions:** [SASRec](./04_SASRec-2018.md), [Pinterest TransAct (2023)](./06_TransAct-Pinterest-2023.md), [Meta HSTU (2024)](./08_Meta-HSTU-Generative-Recommenders-2024.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * Why did omitting softmax normalization in DIN's attention weights improve CTR prediction compared to standard normalized attention?
* **Personal Insights:**
  * _(Add your notes here after reading)_
