---
title: "Training Compute-Optimal Large Language Models"
authors: ["Jordan Hoffmann", "Sebastian Borgeaud", "Arthur Mensch", "Elena Buchatskaya", "Trevor Cai", "Eliza Rutherford", "Diego de Las Casas", "Lisa Anne Hendricks", "Johannes Welbl", "Aidan Clark", "Tom Hennigan", "Eric Noland", "Katie Millican", "George van den Driessche", "Bogdan Damoc", "Aurelia Guy", "Simon Osindero", "Karen Simonyan", "Erich Elsen", "Jack W. Rae", "Oriol Vinyals", "Laurent Sifre"]
year: 2022
venue: "NeurIPS 2022"
url: "https://arxiv.org/abs/2203.15556"
topic: "06-scaling-systems-and-llms"
reading_list: ["ilya-sutskever-30"]
status: "to-read"
tags: ["chinchilla", "scaling-laws", "compute-optimal", "llm", "pretraining"]
---

# Training Compute-Optimal Large Language Models (Chinchilla)

> **Paper:** [arXiv:2203.15556](https://arxiv.org/abs/2203.15556) | **Authors:** Jordan Hoffmann, Oriol Vinyals, Laurent Sifre et al. (DeepMind, 2022) | **Reading List:** Ilya's Top 30 (#30, Companion Classic)

## 📌 Executive Summary
An essential companion to [Kaplan et al.'s Scaling Laws](./02_Scaling-Laws-for-Neural-Language-Models-2020.md). Training over 400 language models from 70M to 16B parameters across 5B to 500B tokens, DeepMind discovered that earlier frontier LLMs (GPT-3 175B, Gopher 280B, Megatron-Turing 530B) were **severely undertrained**: for compute-optimal training, model size $N$ and training tokens $D$ should scale **equally** ($N \propto C^{0.5}, D \propto C^{0.5}$)—roughly **20 tokens per parameter**! Applying this law, the 70B-parameter **Chinchilla** (trained on 1.4T tokens) decisively outperformed the 4x-larger 280B Gopher using the *same* training compute budget while costing 4x less at inference.

---

## 💡 Key Ideas & Core Contributions
* **Three Independent Scaling Analyses:** Uses (1) fixed model sizes across varied token counts, (2) IsoFLOP profiles across fixed compute budgets, and (3) a parametric loss fit:
  $$\hat{L}(N, D) = E + \frac{A}{N^\alpha} + \frac{B}{D^\beta}$$
  All three methods independently converge to equal scaling exponents ($\alpha \approx \beta \approx 0.5$), implying $N_{\text{opt}} \propto C^{0.5}$ and $D_{\text{opt}} \propto C^{0.5}$.
* **Why Kaplan et al. Differed:** Kaplan et al. kept a fixed learning-rate schedule length across all runs and excluded embedding parameters from $N$, biasing optimal allocation toward larger $N$ and fewer tokens $D$. Properly matching cosine LR decay length to each run's token budget revealed the true 1:1 trade-off!
* **The ~20 Tokens/Parameter Rule of Thumb:** At compute-optimal pretraining, $D \approx 20N$ (e.g., 70B parameters $\to$ 1.4T tokens).
* **Beyond Training-Compute Optimality (Inference-Optimal Overtraining):** Highlighted that smaller models trained far *past* the Chinchilla optimum (e.g., Llama 1/2/3 trained at 100–2000+ tokens/parameter) are often preferable in practice once massive inference volume is factored in!

---

## 🔗 Why It Matters for Modern LLMs & GenAI
Chinchilla permanently reshaped how every AI lab allocates compute and data—igniting the modern race for trillions of high-quality tokens, synthetic data generation, and compact, heavily-overtrained open-weights models (Llama, Mistral, Qwen, Gemma) that punch far above their parameter weight class.

---

## ⛓️ Connections & Further Reading
* **Predecessor Revised Here:** [Scaling Laws for Neural Language Models](./02_Scaling-Laws-for-Neural-Language-Models-2020.md), [GPT-3](./03_GPT-3-Few-Shot-Learners-2020.md)
* **Training Infrastructure:** [GPipe](./01_GPipe-2018.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * How does Chinchilla-optimal training ($D \approx 20N$) change when optimizing for *total lifecycle compute* (training + billions of inference queries)?
* **Personal Insights:**
  * _(Add your notes here after reading)_
