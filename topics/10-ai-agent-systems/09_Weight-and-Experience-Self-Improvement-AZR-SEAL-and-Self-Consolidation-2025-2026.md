---
title: "Weight & Experience Self-Improvement: AZR, SEAL, Self-Consolidation & Q-Evolve (2025–2026)"
authors: ["Andrew Zhao", "Adam Zweiger", "et al."]
year: 2026
venue: "NeurIPS 2025 & arXiv (2025–2026)"
url: "https://arxiv.org/abs/2505.03335"
topic: "10-ai-agent-systems"
reading_list: ["ai-agent-systems"]
status: "to-read"
tags: ["agents", "rsi", "self-play", "azr", "seal", "parametric-memory", "self-consolidation", "q-evolve", "continual-learning"]
---

# Weight & Experience Self-Improvement: AZR, SEAL, Self-Consolidation & Q-Evolve (2025–2026)

> **Key Papers:** *Absolute Zero Reasoner (AZR)* ([arXiv:2505.03335](https://arxiv.org/abs/2505.03335), Zhao et al., May 2025) | *SEAL: Self-Adapting Language Models* ([arXiv:2506.10943](https://arxiv.org/abs/2506.10943), Zweiger et al., MIT CSAIL, Jun 2025) | *Self-Consolidation for Self-Evolving Agents* ([arXiv:2602.01966](https://arxiv.org/abs/2602.01966), Feb 2026) | *Scaling Self-Evolving Agents via Parametric Memory* ([arXiv:2606.04536](https://arxiv.org/abs/2606.04536), Jun 2026) | *Q-Evolve* ([arXiv:2606.07367](https://arxiv.org/abs/2606.07367), Jun 2026)

## 📌 Executive Summary
While [DGM and AlphaEvolve](./08_Automated-Agent-Evolution-ADAS-AlphaEvolve-and-Darwin-Godel-Machine-2024-2025.md) evolve the *code harness around a frozen LLM*, a parallel 2025–2026 frontier attacks **weight-level and parametric self-improvement**: how can an agent generate its own curriculum with **zero human data (AZR)**, write its own fine-tuning weight updates (**SEAL**), and consolidate sprawling textual experience logs directly into **compact learnable parameters & co-evolved process rewards** (**Self-Consolidation**, **Parametric Memory**, **Q-Evolve**, 2026)?

---

## 💡 Key Ideas & Core Contributions

### 1. Absolute Zero Reasoner (`arXiv:2505.03335`, May 2025)
* **Zero-Data Self-Play via Code Verification:** Eliminates human-curated training datasets entirely! A single model plays both **Proposer** (inventing novel coding/reasoning tasks across *deduction*, *abduction*, and *induction* calibrated right at its current difficulty frontier) and **Solver** (solving them)—using a **Python execution sandbox** as an infallible ground-truth verifier for RLVR!
* **Breakthrough:** Starting with zero human reasoning data, AZR matched or beat models trained on tens of thousands of curated human math/coding problems!

### 2. SEAL — Self-Adapting Language Models (`arXiv:2506.10943`, MIT CSAIL, Jun 2025)
* **Models Writing Their Own Weight Updates:** Given new documents or novel few-shot tasks, SEAL generates explicit **self-edits** (structured synthetic QA pairs, restatements, and optimization hyperparameters) used to perform gradient updates (LoRA SFT) on its own weights.
* **Outer RL Loop:** Trains the self-edit generator via RL rewarded by *post-update* downstream accuracy—teaching the model *how to teach itself*!

### 3. The 2026 Shift: From Bloated Textual Logs to Parametric Consolidation
By 2026, researchers recognized that pure prompt/memory-based self-evolution hits **context exhaustion, retrieval noise, and shallow imitation**. Three landmark 2026 papers tackle this head-on:
* **Self-Consolidation for Self-Evolving Agents (`arXiv:2602.01966`, Feb 2026):** Combines **contrastive reflection** (distilling both failures *and* successes) with a **self-consolidation** step that internalizes non-parametric textual trajectories directly into compact learnable parameters—preventing context bloat!
* **Scaling Self-Evolving Agents via Parametric Memory (`arXiv:2606.04536`, Jun 2026):** Demonstrates that updating parametric memory/policies lets agents *genuinely internalize and scale* from large rollout volumes where text-retrieval memory plateaus.
* **Q-Evolve (`arXiv:2606.07367`, Jun 2026):** Tackles long-horizon delayed credit assignment by **co-evolving automatic process-reward labeling and policy optimization** inside a unified in-distribution RL loop!

---

## ⛓️ Connections & Further Reading
* **Non-Parametric Memory Baseline:** [05 — Agent Memory Systems: MemGPT, A-MEM & Mem0](./05_Agent-Memory-MemGPT-A-MEM-and-Mem0-2023-2025.md)
* **Code-Level Evolution Counterpart:** [08 — Automated Agent Evolution: ADAS, AlphaEvolve & DGM](./08_Automated-Agent-Evolution-ADAS-AlphaEvolve-and-Darwin-Godel-Machine-2024-2025.md)
* **2026 Swarm RSI, Forgetting & Safety Gates:** [10 — 2026 RSI Frontier: GEA, AIDE², Skill∞ & Certified Safety Gates](./10_2026-Frontier-RSI-Group-Evolution-AIDE2-SkillInf-and-Safety-Gates-2026.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * When should an agent keep learned experience in **non-parametric external memory** (fast, editable, zero catastrophic forgetting) vs. **consolidating it into model weights / LoRA adapters** (`SEAL`, `Self-Consolidation`)?
* **Personal Insights:**
  * _(Add your notes here after reading)_
