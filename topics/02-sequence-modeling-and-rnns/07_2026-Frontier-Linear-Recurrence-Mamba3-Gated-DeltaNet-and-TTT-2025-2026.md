---
title: "2026 Frontier: Linear Recurrence — Mamba-3, Gated DeltaNet & Practical Test-Time Training (2025–2026)"
authors: ["Aaryan Lahoti", "Tri Dao", "Albert Gu", "Songlin Yang", "et al."]
year: 2026
venue: "ICLR 2026 & arXiv (2025–2026)"
url: "https://arxiv.org/abs/2603.15569"
topic: "02-sequence-modeling-and-rnns"
reading_list: ["frontier-2026"]
status: "to-read"
tags: ["sequence-modeling", "mamba-3", "ssm", "gated-deltanet", "linear-attention", "ttt", "2026-frontier"]
---

# 2026 Frontier: Linear Recurrence — Mamba-3, Gated DeltaNet & Practical Test-Time Training (2025–2026)

> **Key Papers:** *Mamba-3* ([arXiv:2603.15569](https://arxiv.org/abs/2603.15569), Lahoti et al., ICLR 2026) | *Gated DeltaNet & Hybrid Linear–Attention Stacks* (Qwen3-Next, Kimi Linear) | *FlashLinearAttention* | *In-Place TTT & Modular TTT* (2026)

## 📌 Executive Summary
Recurrent sequence modeling has roared back to the frontier in **2025–2026**—not as sequential LSTMs, but as **hardware-parallelizable linear/gated recurrences, MIMO State Space Models, and fast-weight Test-Time Training (TTT)**! Rather than trying to completely abolish softmax attention, 2026's dominant recipe pairs **Mamba-3** or **Gated DeltaNet** layers (constant $O(1)$ inference memory!) with periodic full/latent attention layers (typically 3:1 ratios) to get both massive long-context throughput and exact recall!

---

## 💡 Key 2025–2026 Breakthroughs
* **Mamba-3 (`arXiv:2603.15569`, ICLR 2026 — "Inference-First" SSM):** Fixes the state-tracking and expressivity weaknesses of Mamba-2 via three control-theoretic upgrades:
  1. **Exponential-Trapezoidal Discretization:** Richer continuous-to-discrete transition dynamics.
  2. **Complex-Valued State Updates:** Dramatically boosts formal state tracking (parity, modular arithmetic, code state) without increasing inference latency!
  3. **MIMO (Multi-Input, Multi-Output) Formulation:** Processes vector-valued streams rather than scalar channels, pushing the quality–throughput Pareto frontier!
* **Gated DeltaNet & Production 3:1 Hybrid Stacks:** Combines data-dependent forgetting gates with the **Delta Rule** (actively *erasing* outdated key–value associations before writing new ones—solving linear attention's associative memory collisions!). Widely adopted in 2025–2026 open-weight frontier models (e.g., **Qwen3-Next**, **Kimi Linear**) interleaved 3:1 with Multi-Head Latent Attention (MLA), accelerated by **FlashLinearAttention** kernels.
* **Unifying Test-Time Training & Linear Attention (2026):** Theoretical work (*"Test-Time Training is Secretly Linear Attention"*) proved that KV-binding fast-weight TTT reduces to parallelizable linear operators—while **In-Place TTT** (repurposing standard MLP projections as fast weights without retraining from scratch) and **Modular TTT** turned online inner-loop learning into drop-in upgrades for pretrained LLMs!

---

## ⛓️ Connections & Further Reading
* **Classic Recurrent Roots:** [02 — Understanding LSTM Networks](./02_Understanding-LSTM-Networks-2015.md)
* **Attention & Memory Counterparts:** [Topic 03 — FlashAttention-4, mHC & Engram](../03-attention-and-transformers/04_2026-Frontier-FlashAttention4-mHC-and-Engram-2026.md), [Topic 05 — Titans & MIRAS](../05-memory-reasoning-and-graphs/05_2026-Frontier-Neural-Memory-Titans-Latent-Reasoning-and-GFMs-2025-2026.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Personal Insights:**
  * _(Add your notes here after reading)_
