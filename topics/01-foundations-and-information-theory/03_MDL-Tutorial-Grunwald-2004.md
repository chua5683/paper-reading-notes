---
title: "A Tutorial Introduction to the Minimum Description Length Principle"
authors: ["Peter D. Grünwald"]
year: 2004
venue: "arXiv (MIT Press Book Chapter)"
url: "https://arxiv.org/abs/math/0406077"
topic: "01-foundations-and-information-theory"
reading_list: ["ilya-sutskever-30"]
status: "to-read"
tags: ["mdl", "information-theory", "model-selection", "compression", "statistics"]
---

# A Tutorial Introduction to the Minimum Description Length Principle

> **Paper:** [arXiv:math/0406077](https://arxiv.org/abs/math/0406077) | **Author:** Peter D. Grünwald (2004) | **Reading List:** Ilya's Top 30 (#24)

## 📌 Executive Summary
Peter Grünwald provides the canonical, mathematically accessible introduction to the **Minimum Description Length (MDL)** principle—Rissanen's formalization of Occam's Razor via data compression. The tutorial develops MDL from first principles, linking probability distributions to code lengths via Kraft's inequality, progressing from crude two-part MDL to modern refined MDL (Normalized Maximum Likelihood, Bayesian marginal likelihood, and prequential coding).

---

## 💡 Key Ideas & Core Contributions
* **Compression as Learning:** Any regularity in data can be used to compress it; therefore, the hypothesis that captures the most regularity yields the shortest total description length.
* **Probability–Code Length Duality:** By Kraft's inequality and Shannon's source coding theorem, every probability distribution $P(x)$ corresponds to an ideal code length $L(x) = -\log_2 P(x)$ bits.
* **Two-Part vs. Refined MDL:**
  * *Crude (Two-Part) MDL:* $\min_H [L(H) + L(D \mid H)]$, balancing model complexity against data fit.
  * *Refined MDL:* Uses universal coding (e.g., Normalized Maximum Likelihood / Shtarkov distribution, Bayesian mixture coding, or **prequential / sequential prediction**) to avoid arbitrary encodings of $H$.
* **Prequential Coding & Next-Token Prediction:** Shows that compressing a sequence $x_1, \dots, x_n$ online by predicting $P(x_t \mid x_{<t})$ and summing $-\log_2 P(x_t \mid x_{<t})$ is mathematically equivalent to MDL model selection!

---

## 🔗 Why It Matters for Modern LLMs & GenAI
Autoregressive LLM training minimizes cumulative cross-entropy loss $\sum_t -\log P_\theta(x_t \mid x_{<t})$—which is literally **prequential MDL coding**! This tutorial explains from first principles why predicting the next token well forces a model to learn compact, generalizable representations of the underlying data-generating process.

---

## ⛓️ Connections & Further Reading
* **Applied to Neural Nets:** [Keeping Neural Networks Simple (MDL)](./04_Keeping-Neural-Networks-Simple-MDL-1993.md)
* **Algorithmic Counterpart:** [Kolmogorov Complexity and Algorithmic Randomness](./05_Kolmogorov-Complexity-and-Algorithmic-Randomness-2017.md)
* **Empirical Scaling:** [Scaling Laws for Neural Language Models](../06-scaling-systems-and-llms/02_Scaling-Laws-for-Neural-Language-Models-2020.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * Why does prequential (sequential) code length connect directly to both Bayesian marginal likelihood and LLM cross-entropy loss?
* **Personal Insights:**
  * _(Add your notes here after reading)_
