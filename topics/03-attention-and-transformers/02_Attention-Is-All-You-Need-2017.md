---
title: "Attention Is All You Need"
authors: ["Ashish Vaswani", "Noam Shazeer", "Niki Parmar", "Jakob Uszkoreit", "Llion Jones", "Aidan N. Gomez", "Łukasz Kaiser", "Illia Polosukhin"]
year: 2017
venue: "NeurIPS 2017"
url: "https://arxiv.org/abs/1706.03762"
topic: "03-attention-and-transformers"
reading_list: ["ilya-sutskever-30"]
status: "to-read"
tags: ["transformer", "self-attention", "multi-head-attention", "llm-architecture", "seq2seq"]
---

# Attention Is All You Need (The Transformer)

> **Paper:** [arXiv:1706.03762](https://arxiv.org/abs/1706.03762) | **Authors:** Vaswani et al. (2017) | **Reading List:** Ilya's Top 30 (#14)

## 📌 Executive Summary
Arguably the most consequential architecture paper of modern AI. The authors discard recurrence and convolutions entirely, introducing the **Transformer**—built purely from stacked **Multi-Head Self-Attention**, position-wise feed-forward networks, residual connections, and Layer Normalization. Because self-attention processes all tokens in parallel with $O(1)$ path length between any two positions, Transformers unlocked massive GPU parallelism and became the universal backbone of LLMs, Vision Transformers, and Diffusion Transformers.

---

## 💡 Key Ideas & Core Contributions
* **Scaled Dot-Product Attention:**
  $$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{Q K^T}{\sqrt{d_k}}\right) V$$
  Dividing by $\sqrt{d_k}$ keeps dot-product variance near $1$, preventing softmax saturation and vanishing gradients.
* **Multi-Head Attention (MHA):** Projects $Q, K, V$ into $h$ parallel lower-dimensional subspaces so the model can jointly attend to different representational subspaces (syntax, coreference, locality, semantics) at different positions.
* **Positional Encodings:** Because self-attention is inherently permutation-equivariant, sinusoidal positional encodings (later succeeded by RoPE/ALiBi) inject sequence order information.
* **Residual Stream + LayerNorm + FFN:** Each block alternates token-mixing (self-attention) with channel-mixing (two-layer MLP), wrapped in residual connections (`x + Sublayer(x)`) that preserve clean gradient flow across deep stacks.
* **Parallel Training Efficiency:** Replaces sequential $O(n)$ recurrent steps with $O(1)$ parallel matrix multiplications (at $O(n^2)$ memory/compute in sequence length), achieving SOTA WMT14 translation at a fraction of prior training compute.

---

## 🔗 Why It Matters for Modern LLMs & GenAI
Every frontier LLM (GPT, Claude, Gemini, Llama), modern multimodal model, and modern diffusion backbone ([DiT](../07-generative-models-and-diffusion/03_DiT-2023.md), [SD3](../07-generative-models-and-diffusion/04_SD3-2024.md)) is a direct descendant of this architecture. Mastering every line of this paper—paired with [The Annotated Transformer](./03_Annotated-Transformer-2018.md)—is essential for deep learning fluency.

---

## ⛓️ Connections & Further Reading
* **Line-by-Line Code Walkthrough:** [The Annotated Transformer](./03_Annotated-Transformer-2018.md)
* **Direct Predecessors:** [Bahdanau Attention](./01_Bahdanau-Attention-NMT-2014.md), [Identity Mappings in ResNets](../04-vision-speech-and-perception/04_Identity-Mappings-in-ResNets-2016.md), [Order Matters: Seq2Seq for Sets](../02-sequence-modeling-and-rnns/06_Order-Matters-Seq2Seq-for-Sets-2015.md)
* **Scaling & Impact:** [Scaling Laws](../06-scaling-systems-and-llms/02_Scaling-Laws-for-Neural-Language-Models-2020.md), [GPT-3](../06-scaling-systems-and-llms/03_GPT-3-Few-Shot-Learners-2020.md), [Cross-Attention Concept](../../concepts/Cross-Attention.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * What changed between the original Post-LN Transformer here and modern Pre-LN + RMSNorm + SwiGLU + RoPE decoder-only LLMs?
* **Personal Insights:**
  * _(Add your notes here after reading)_
