---
title: "Recurrent Neural Network Regularization"
authors: ["Wojciech Zaremba", "Ilya Sutskever", "Oriol Vinyals"]
year: 2014
venue: "arXiv"
url: "https://arxiv.org/abs/1409.2329"
topic: "02-sequence-modeling-and-rnns"
reading_list: ["ilya-sutskever-30"]
status: "to-read"
tags: ["rnn", "lstm", "dropout", "regularization", "language-modeling"]
---

# Recurrent Neural Network Regularization

> **Paper:** [arXiv:1409.2329](https://arxiv.org/abs/1409.2329) | **Authors:** Wojciech Zaremba, Ilya Sutskever, Oriol Vinyals (2014) | **Reading List:** Ilya's Top 30 (#5)

## 📌 Executive Summary
Before this paper, standard **dropout** failed catastrophically when applied naively to Recurrent Neural Networks because repeatedly injecting noise along recurrent connections destroyed the network's ability to store long-term memory. Zaremba, Sutskever, and Vinyals introduced a deceptively simple fix: **apply dropout only to the non-recurrent (vertical, between-layer) connections**, leaving the recurrent (horizontal, temporal) connections untouched—immediately unlocking dramatic gains on language modeling, speech, captioning, and translation.

---

## 💡 Key Ideas & Core Contributions
* **Why Naive RNN Dropout Fails:** If dropout is applied to the recurrent state $h_{t-1} \to h_t$, information carried over $T$ steps suffers $T$ independent dropout corruptions, exponentially decaying signal retention.
* **Non-Recurrent Dropout:** In a multi-layer LSTM of depth $L$, dropout operator $\mathbf{D}(\cdot)$ is applied strictly to the feed-forward inputs $h_t^{l-1}$ moving vertically from layer $l-1$ to layer $l$, never horizontally from $h_{t-1}^l$ to $h_t^l$:
  $$\begin{pmatrix} i \\ f \\ o \\ g \end{pmatrix} = \begin{pmatrix} \sigma \\ \sigma \\ \sigma \\ \tanh \end{pmatrix} T_{2n, 4n} \begin{pmatrix} \mathbf{D}(h_t^{l-1}) \\ h_{t-1}^l \end{pmatrix}$$
* **Bounded Corruption:** Any signal passing from input at time $t_1$ to output at time $t_2$ undergoes dropout at most $L+1$ times (bounded by depth, independent of sequence length $t_2 - t_1$).
* **Empirical Breakthrough:** Substantially reduced perplexity on Penn Treebank (PTB) and improved performance on speech recognition, machine translation, and image captioning, enabling much larger and deeper LSTMs to generalize.

---

## 🔗 Why It Matters for Modern LLMs & GenAI
A textbook lesson in **respecting inductive bias and gradient/signal highways** when applying regularization. The same design principle—preserving clean residual/temporal pathways while regularizing transformation sub-layers—directly informs how dropout and LayerNorm are placed in Transformers and deep ResNets.

---

## ⛓️ Connections & Further Reading
* **LSTM Basics:** [Understanding LSTM Networks](./02_Understanding-LSTM-Networks-2015.md)
* **Scaled Application:** [Sequence to Sequence Learning with Neural Networks](./04_Seq2Seq-Learning-2014.md)
* **Information-Theoretic Regularization:** [Keeping Neural Networks Simple (MDL)](../01-foundations-and-information-theory/04_Keeping-Neural-Networks-Simple-MDL-1993.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * How does Zaremba's non-recurrent dropout compare to later variational dropout (Gal & Ghahramani, 2016), which reuses the same dropout mask across all time steps?
* **Personal Insights:**
  * _(Add your notes here after reading)_
