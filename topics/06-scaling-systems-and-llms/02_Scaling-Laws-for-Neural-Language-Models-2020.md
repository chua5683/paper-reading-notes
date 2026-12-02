---
title: "Scaling Laws for Neural Language Models"
authors: ["Jared Kaplan", "Sam McCandlish", "Tom Henighan", "Tom B. Brown", "Benjamin Chess", "Rewon Child", "Scott Gray", "Alec Radford", "Jeffrey Wu", "Dario Amodei"]
year: 2020
venue: "arXiv (OpenAI)"
url: "https://arxiv.org/abs/2001.08361"
topic: "06-scaling-systems-and-llms"
reading_list: ["ilya-sutskever-30"]
status: "to-read"
tags: ["scaling-laws", "power-laws", "compute-optimal", "llm", "pretraining"]
---

# Scaling Laws for Neural Language Models

> **Paper:** [arXiv:2001.08361](https://arxiv.org/abs/2001.08361) | **Authors:** Jared Kaplan, Sam McCandlish, Dario Amodei et al. (OpenAI, 2020) | **Reading List:** Ilya's Top 30 (#23)

## 📌 Executive Summary
This landmark empirical study transformed AI from alchemy into predictive physics. Testing autoregressive Transformers across over seven orders of magnitude in compute, dataset size, and model size, OpenAI demonstrated that cross-entropy test loss follows **remarkably smooth power laws** in model parameters ($N$), dataset tokens ($D$), and training compute ($C$)—largely independent of fine-grained architectural tweaks (depth vs. width, attention head count) within wide ranges!

---

## 💡 Key Ideas & Core Contributions
* **Clean Power-Law Scaling:** When not bottlenecked by the other two factors, validation loss scales predictably as:
  $$L(N) \approx \left(\frac{N_c}{N}\right)^{\alpha_N}, \qquad L(D) \approx \left(\frac{D_c}{D}\right)^{\alpha_D}, \qquad L(C_{\min}) \approx \left(\frac{C_c^{\min}}{C_{\min}}\right)^{\alpha_C^{\min}}$$
  with $\alpha_N \approx 0.076$, $\alpha_D \approx 0.095$, and $\alpha_C^{\min} \approx 0.050$.
* **Scale Dominates Architecture Hyperparameters:** Within broad bounds, aspect ratio (depth vs. width), feed-forward ratio, and number of heads have surprisingly tiny effects compared to total non-embedding parameter count $N$. (Transformers still beat LSTMs by a large constant factor and better context utilization.)
* **Larger Models Are More Sample-Efficient:** Bigger models reach the same validation loss in significantly fewer tokens and fewer optimization steps, motivating training large models *well before full convergence* when compute-constrained.
* **Kaplan Allocation Rule (Later Refined by Chinchilla):** Predicted that for a fixed compute budget $C$, most extra compute should go into parameters ($N \propto C^{0.73}$) rather than tokens ($D \propto C^{0.27}$)—a conclusion later revised to $N \propto C^{0.5}, D \propto C^{0.5}$ in [Chinchilla](./04_Chinchilla-Compute-Optimal-LLMs-2022.md) after accounting for cosine learning-rate schedules and embedding parameters!

---

## 🔗 Why It Matters for Modern LLMs & GenAI
This paper is the **strategic blueprint of the entire modern LLM industry**. It justified billion-dollar training clusters by showing that loss improvements don't abruptly plateau—and that small-scale pilot runs can accurately forecast the exact loss of a 1000x larger frontier training run before committing compute!

---

## ⛓️ Connections & Further Reading
* **Immediate Follow-Up (175B Scale):** [GPT-3: Language Models are Few-Shot Learners](./03_GPT-3-Few-Shot-Learners-2020.md)
* **Critical Refinement:** [Chinchilla: Training Compute-Optimal LLMs](./04_Chinchilla-Compute-Optimal-LLMs-2022.md)
* **Parallel Scaling in Vision/Diffusion:** [DiT-2023](../07-generative-models-and-diffusion/03_DiT-2023.md)
* **Theoretical Context:** [MDL Tutorial](../01-foundations-and-information-theory/03_MDL-Tutorial-Grunwald-2004.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * Why did Kaplan et al. underestimate the optimal data scaling exponent ($\beta \approx 0.27$) compared to Chinchilla ($\beta \approx 0.50$)?
* **Personal Insights:**
  * _(Add your notes here after reading)_
