---
title: "Relational Recurrent Neural Networks"
authors: ["Adam Santoro", "Ryan Faulkner", "David Raposo", "Jack Rae", "Mike Chrzanowski", "Théophane Weber", "Daan Wierstra", "Oriol Vinyals", "Razvan Pascanu", "Timothy Lillicrap"]
year: 2018
venue: "NeurIPS 2018"
url: "https://arxiv.org/abs/1806.01822"
topic: "05-memory-reasoning-and-graphs"
reading_list: ["ilya-sutskever-30"]
status: "to-read"
tags: ["relational-memory", "rmc", "self-attention", "rnn", "working-memory", "reasoning"]
---

# Relational Recurrent Neural Networks

> **Paper:** [arXiv:1806.01822](https://arxiv.org/abs/1806.01822) | **Authors:** Adam Santoro et al. (DeepMind, 2018) | **Reading List:** Ilya's Top 30 (#19)

## 📌 Executive Summary
Building directly on [Relation Networks](./03_Relation-Networks-2017.md) and [Transformers](../03-attention-and-transformers/02_Attention-Is-All-You-Need-2017.md), this paper observes that standard RNNs and memory-augmented networks (like NTMs) store separate memory slots that **cannot interact with one another** to reason across time. The authors introduce the **Relational Memory Core (RMC)**, which applies **multi-head dot-product self-attention** across a matrix of persistent memory slots at every time step—dramatically outperforming LSTMs on sequential relational reasoning, language modeling, and RL tasks like BoxWorld.

---

## 💡 Key Ideas & Core Contributions
* **Memory Slots That Communicate:** Instead of a single hidden vector $h_t$, the RMC maintains a memory matrix $M_t \in \mathbb{R}^{N \times d}$ of $N$ distinct memory slots.
* **Self-Attention Over Memory + Input:** At each step $t$, the new input $x_t$ is appended as an extra row $[M_t; x_t]$, and **multi-head dot-product self-attention** lets every memory slot attend to both the new input *and* every other memory slot:
  $$\tilde{M}_{t+1} = \text{LayerNorm}\left(M_t + \text{MHA}(Q=M_t, K=[M_t; x_t], V=[M_t; x_t])\right)$$
  followed by a residual row-wise MLP and LSTM-style forget/input gating for stable temporal updates!
* **Benchmarking Sequential Relational Reasoning:** Introduces the $n$-th farthest vector task and analyzes BoxWorld (combinatorial RL planning), proving that standard LSTMs fail when reasoning requires comparing stored memories over time, whereas RMC succeeds cleanly.
* **Language Modeling Gains:** Also improved WikiText-103 and GigaWord perplexity over tuned LSTM baselines.

---

## 🔗 Why It Matters for Modern LLMs & GenAI
The Relational Memory Core is a fascinating bridge between **Recurrent State-Space Models and Transformers**: it uses a *fixed-size* persistent set of slots updated via self-attention at $O(1)$ per-step memory cost—foreshadowing modern architectures like **Perceiver IO, Recurrent Memory Transformers (RMT), Compressive Transformers, and slot-based memory agents**.

---

## ⛓️ Connections & Further Reading
* **Direct Predecessors:** [Relation Networks](./03_Relation-Networks-2017.md), [Neural Turing Machines](./01_Neural-Turing-Machines-2014.md), [Attention Is All You Need](../03-attention-and-transformers/02_Attention-Is-All-You-Need-2017.md)
* **Gating Mechanism:** [Understanding LSTM Networks](../02-sequence-modeling-and-rnns/02_Understanding-LSTM-Networks-2015.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * How does RMC's fixed-slot self-attention memory compare to modern sliding-window / recurrent memory extensions for ultra-long-context LLMs?
* **Personal Insights:**
  * _(Add your notes here after reading)_
