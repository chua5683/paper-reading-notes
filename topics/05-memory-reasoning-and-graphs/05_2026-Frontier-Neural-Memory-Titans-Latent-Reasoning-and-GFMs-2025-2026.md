---
title: "2026 Frontier: Neural Long-Term Memory (Titans/MIRAS), Latent Reasoning & Graph Foundation Models (2025–2026)"
authors: ["Ali Behrouz", "Vahab Mirrokni", "Berdoz et al.", "Google Research", "ICML 2026 Authors"]
year: 2026
venue: "ICML 2026 & arXiv (2025–2026)"
url: "https://arxiv.org/abs/2501.00663"
topic: "05-memory-reasoning-and-graphs"
reading_list: ["frontier-2026"]
status: "to-read"
tags: ["neural-memory", "titans", "miras", "latent-reasoning", "coconut", "graph-foundation-models", "2026-frontier"]
---

# 2026 Frontier: Neural Long-Term Memory (Titans/MIRAS), Latent Reasoning & Graph Foundation Models (2025–2026)

> **Key Papers:** *Titans: Learning to Memorize at Test Time* ([arXiv:2501.00663](https://arxiv.org/abs/2501.00663), Behrouz et al., Google Research) & *MIRAS* / *Proteus* (2026) | *COCONUT* & *Reasoning in Memory (RiM)* (2026) | *Reasoning Structure of LLMs* ([arXiv:2606.03883](https://arxiv.org/abs/2606.03883), ICML 2026) | *GraphBFF*, *R-GFM* & *G-reasoner* (2026)

## 📌 Executive Summary
A decade after [Neural Turing Machines](./01_Neural-Turing-Machines-2014.md) and [MPNNs](./02_Neural-Message-Passing-MPNN-2017.md), **2025–2026** finally realized scalable **neural long-term working memory**, **silent latent reasoning**, and **billion-scale Graph Foundation Models**! Rather than relying solely on quadratic KV-caches or verbose English Chains-of-Thought, these systems update internal neural memory at test time, reason in continuous hidden states, and unify graph topology with LLM reasoning.

---

## 💡 Key 2025–2026 Breakthroughs
* **Titans, MIRAS & Proteus (Test-Time Neural Long-Term Memory):**
  * **Titans (`arXiv:2501.00663`, Google Research):** Pairs short-term attention with a deep **neural long-term memory module** whose weights update online at test time driven by a **"surprise" metric** (gradient magnitude of unexpected inputs) plus adaptive forgetting—scaling needle-in-a-haystack recall cleanly past **2M+ tokens**!
  * **MIRAS** unifies modern sequence/memory designs as attentional bias + retention + memory update rules, while **Proteus (2026)** prevents early-token "memory pollution" by incrementally activating memory capacity as context grows.
* **Latent Reasoning (`COCONUT`) & Reasoning in Memory (`RiM`, 2026):**
  * **COCONUT** feeds continuous final hidden states directly back as input embeddings—acting as a **silent latent breadth-first search** without prematurely collapsing onto discrete text tokens!
  * **RiM (2026)** unlocks internal working memory via dedicated memory-token blocks processed in a single pass, separating silent internal computation from output decoding.
* **Graph Foundation Models (`GraphBFF`, `R-GFM`, `G-reasoner`, `KGPFN`) & Reasoning Graphs (`arXiv:2606.03883`, ICML 2026):**
  * **GraphBFF** establishes billion-parameter scaling laws for heterogeneous Graph Foundation Models; **R-GFM** builds multi-scale Riemannian Graph-of-Graphs; **G-reasoner** fuses conditional message passing with LLMs for multi-hop KGQA; and **Reasoning Structure (`2606.03883`)** parses LLM reasoning traces into verifiable logical dependency graphs!

---

## ⛓️ Connections & Further Reading
* **Foundations in This Topic:** [01 — Neural Turing Machines](./01_Neural-Turing-Machines-2014.md), [02 — MPNN](./02_Neural-Message-Passing-MPNN-2017.md), [04 — Relational RNNs](./04_Relational-RNNs-2018.md)
* **External Agent Memory Counterpart:** [Topic 10 — MemGPT, A-MEM & Mem0](../10-ai-agent-systems/05_Agent-Memory-MemGPT-A-MEM-and-Mem0-2023-2025.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Personal Insights:**
  * _(Add your notes here after reading)_
