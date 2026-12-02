---
title: "2026 Frontier: Compression, MDL, Singular Learning Theory & Kolmogorov Scaling (2025–2026)"
authors: ["Lincen Yang", "Jun Wan", "Zhixuan Pan", "et al."]
year: 2026
venue: "ICLR 2026, NeurIPS & arXiv (2025–2026)"
url: "https://arxiv.org/abs/2610.21376"
topic: "01-foundations-and-information-theory"
reading_list: ["frontier-2026"]
status: "to-read"
tags: ["information-theory", "mdl", "kolmogorov-complexity", "singular-learning-theory", "scaling-laws", "2026-frontier"]
---

# 2026 Frontier: Compression, MDL, Singular Learning Theory & Kolmogorov Scaling (2025–2026)

> **Key Papers:** *Does Compression Imply Generalization? A Minimum Description Length Perspective* ([arXiv:2610.21376](https://arxiv.org/abs/2610.21376), Yang et al., Oct 2026) | *Compressibility Measures Complexity: MDL Meets Singular Learning Theory* ([arXiv:2510.12077](https://arxiv.org/abs/2510.12077), Oct 2025) | *Bridging Kolmogorov Complexity and Deep Learning* ([arXiv:2509.22445](https://arxiv.org/abs/2509.22445), ICLR 2026) | *Unifying Two Types of Scaling Laws via Conditional Kolmogorov Complexity* ([arXiv:2501.06802](https://arxiv.org/abs/2501.06802), 2025)

## 📌 Executive Summary
Classic MDL and Kolmogorov complexity ([03](./03_MDL-Tutorial-Grunwald-2004.md)–[05](./05_Kolmogorov-Complexity-and-Algorithmic-Randomness-2017.md)) struggled to produce tight, computable generalization bounds for modern over-parameterized Transformers. In **2025–2026**, four breakthroughs directly bridged algorithmic information theory to real LLMs—connecting **prequential trajectory regret**, **Singular Learning Theory (SLT)**, **weight-norm/grokking priors**, and **both pretraining and test-time compute scaling laws** under one unified compression framework!

---

## 💡 Key 2025–2026 Breakthroughs
* **Computable Trajectory-Based MDL Bounds (`arXiv:2610.21376`, Oct 2026):** Computes *prequential regret* directly along SGD training trajectories to bound effective parameter description length and derive practical PAC–MDL generalization bounds—testing rigorously *when* compression truly implies generalization!
* **MDL Meets Singular Learning Theory (`arXiv:2510.12077`, 2025/2026):** Connects practical weight compressibility (quantization, low-rank factorization) to Watanabe's **Local Learning Coefficient (LLC)** from Singular Learning Theory, empirically demonstrating across the Pythia LLM suite why effective dimensionality—not raw parameter count—governs true complexity.
* **Asymptotically Optimal Description-Length Objectives for Transformers (`arXiv:2509.22445`, ICLR 2026):** Designs variational Kolmogorov-inspired objectives that push Transformers toward minimal-description algorithmic solutions with strong out-of-distribution generalization.
* **Unifying Pretraining & Test-Time Scaling via Conditional Kolmogorov Complexity (`arXiv:2501.06802`):** Frames pretraining scaling (more parameters/data) and test-time compute scaling (longer intermediate thinking chains) as dual computational approximations to **conditional Kolmogorov complexity** $K(y \mid x)$—plus NeurIPS Spotlight *Syntax–Knowledge* two-part coding models explaining why LLMs acquire grammar smoothly yet hallucinate rare long-tail facts!

---

## ⛓️ Connections & Further Reading
* **Foundations in This Topic:** [03 — MDL Tutorial](./03_MDL-Tutorial-Grunwald-2004.md), [04 — Hinton & van Camp MDL](./04_Keeping-Neural-Networks-Simple-MDL-1993.md), [05 — Kolmogorov Complexity](./05_Kolmogorov-Complexity-and-Algorithmic-Randomness-2017.md)
* **Empirical Test-Time Scaling Counterpart:** [Topic 06 — 2026 Test-Time Scaling & Policy of Thoughts](../06-scaling-systems-and-llms/05_2026-Frontier-Test-Time-Training-Reasoning-Regimes-and-Overthinking-2026.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Personal Insights:**
  * _(Add your notes here after reading)_
