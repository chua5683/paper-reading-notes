---
title: "Neural Machine Translation by Jointly Learning to Align and Translate"
authors: ["Dzmitry Bahdanau", "Kyunghyun Cho", "Yoshua Bengio"]
year: 2014
venue: "ICLR 2015"
url: "https://arxiv.org/abs/1409.0473"
topic: "03-attention-and-transformers"
reading_list: ["ilya-sutskever-30"]
status: "to-read"
tags: ["attention", "bahdanau-attention", "seq2seq", "machine-translation", "nmt"]
---

# Neural Machine Translation by Jointly Learning to Align and Translate (Bahdanau Attention)

> **Paper:** [arXiv:1409.0473](https://arxiv.org/abs/1409.0473) | **Authors:** Dzmitry Bahdanau, Kyunghyun Cho, Yoshua Bengio (2014) | **Reading List:** Ilya's Top 30 (#15)

## 📌 Executive Summary
This seminal paper invented the modern **neural attention mechanism**. Diagnosing the fatal flaw of vanilla Seq2Seq—compressing an arbitrarily long source sentence into a single fixed-length context vector—Bahdanau, Cho, and Bengio allowed the decoder to dynamically "search" and attend over *all* encoder hidden states at every decoding step, eliminating length degradation and launching the attention revolution.

---

## 💡 Key Ideas & Core Contributions
* **Breaking the Fixed-Vector Bottleneck:** Instead of conditioning the decoder on one static vector $v$, the model computes a dynamic context vector $c_i$ at each target step $i$ as a weighted sum over all bidirectional encoder annotations $h_1, \dots, h_{T_x}$:
  $$c_i = \sum_{j=1}^{T_x} \alpha_{ij} h_j, \qquad \alpha_{ij} = \frac{\exp(e_{ij})}{\sum_{k=1}^{T_x} \exp(e_{ik})}$$
* **Additive (Bahdanau) Alignment Model:** Computes alignment energy $e_{ij} = v_a^T \tanh(W_a s_{i-1} + U_a h_j)$ jointly trained via backpropagation with the rest of the network—no explicit word alignments required!
* **Bidirectional Encoder:** Concatenates forward and backward RNN states $h_j = [\overrightarrow{h}_j; \overleftarrow{h}_j]$ so every source annotation summarizes both left and right context.
* **Emergent Soft Alignment Matrices:** Visualizing $\alpha_{ij}$ revealed clean, interpretable word-to-word and phrase-to-phrase translation alignments (including non-monotonic word reorderings between English and French).

---

## 🔗 Why It Matters for Modern LLMs & GenAI
This is the direct origin of **attention** in deep learning. Once attention could route information directly across arbitrary token distances in $O(1)$ path length, the next logical leap was asking: *do we even need the RNN at all?*—which produced [Attention Is All You Need](./02_Attention-Is-All-You-Need-2017.md).

---

## ⛓️ Connections & Further Reading
* **Problem It Solved:** [Sequence to Sequence Learning with Neural Networks](../02-sequence-modeling-and-rnns/04_Seq2Seq-Learning-2014.md)
* **Direct Successor:** [Attention Is All You Need](./02_Attention-Is-All-You-Need-2017.md), [Cross-Attention Concept](../../concepts/Cross-Attention.md)
* **Creative Repurposing:** [Pointer Networks](../02-sequence-modeling-and-rnns/05_Pointer-Networks-2015.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * How does additive (Bahdanau) attention differ computationally and expressively from scaled dot-product (Vaswani) attention?
* **Personal Insights:**
  * _(Add your notes here after reading)_
