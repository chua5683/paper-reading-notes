---
title: "Agentic RAG: Self-RAG, CRAG & Search-R1"
authors: ["Akari Asai", "Zeqiu Wu", "Yizhong Wang", "Avirup Sil", "Hannaneh Hajishirzi", "Shi-Qi Yan", "Jia-Chen Gu", "Yun Zhu", "Zhen-Hua Ling", "Bowen Jin", "Hansi Zeng", "Zhenrui Yue", "Jiawei Han", "et al."]
year: 2025
venue: "ICLR 2024 & arXiv (2024–2025)"
url: "https://arxiv.org/abs/2310.11511"
topic: "10-ai-agent-systems"
reading_list: ["ai-agent-systems"]
status: "to-read"
tags: ["agents", "agentic-rag", "self-rag", "crag", "search-r1", "deep-research", "rl"]
---

# Agentic RAG: Self-RAG, CRAG & Search-R1

> **Papers:** *Self-RAG* ([arXiv:2310.11511](https://arxiv.org/abs/2310.11511), Asai et al., ICLR 2024), *CRAG: Corrective Retrieval Augmented Generation* ([arXiv:2401.15884](https://arxiv.org/abs/2401.15884), Yan et al., 2024), & *Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning* ([arXiv:2503.09516](https://arxiv.org/abs/2503.09516), Jin, Jiawei Han et al., 2025)

## 📌 Executive Summary
Classic "naive RAG" follows a rigid single-shot pipeline (`embed query → fetch top-k chunks → stuff into prompt`) that blindly retrieves even when unnecessary and hallucinates whenever retrieval returns noisy or off-topic chunks. **Agentic RAG** replaces that static pipe with a **dynamic decision loop**—evolving from learned self-reflection tokens (**Self-RAG**) and corrective fallback routing (**CRAG**) to **end-to-end RL-trained multi-turn search agents** (**Search-R1**) that autonomously decompose questions, search, verify, and iterate like human researchers!

---

## 💡 Key Ideas & Core Contributions
* **Self-RAG (Adaptive Retrieval & Self-Critique Tokens, 2023/2024):**
  * Trains the LLM to emit special **reflection tokens** on demand: `[Retrieve]` (do I even need external docs?), `[ISREL]` (is this passage relevant?), `[ISSUP]` (is my generated claim actually supported by the passage?), and `[ISUSE]` (is the answer useful?).
  * Enables controllable segment-level beam decoding weighted by factual support—boosting citation accuracy and beating naive RAG across QA and fact verification.
* **CRAG (Corrective RAG, 2024):**
  * Inserts a lightweight **Retrieval Evaluator** grading retrieved docs into three confidence buckets: **Correct** (decompose-then-recompose only key knowledge strips), **Incorrect** (discard bad chunks and fall back to **live web search** + query rewriting), or **Ambiguous** (blend both!).
  * Plug-and-play guardrail against garbage-in-garbage-out retrieval.
* **Search-R1 (End-to-End RL for Interleaved Reasoning & Search, 2025):**
  * Applies outcome-based **Reinforcement Learning (PPO / GRPO)** so a reasoning LLM learns *by itself* when to emit `<search>query</search>` tags inside its `<think>` chain, inspect `<information>` results, refine queries across multiple hops, and synthesize the final answer!
  * **Key Training Trick — Retrieved-Token Loss Masking:** Masks out externally retrieved document tokens from the RL policy-gradient loss so gradients optimize *only* the model's own reasoning and search-query decisions, stabilizing multi-turn RL!

---

## 🔗 Why It Matters Today
Static vector RAG is rapidly converging with **Agentic Search / Deep Research**: modern agents combine hybrid first-stage retrieval ([SPLADE](../09-search-and-ranking/03_SPLADE-v2-Sparse-Neural-Retrieval-2021.md) + [ColBERTv2](../09-search-and-ranking/04_ColBERTv2-Late-Interaction-2022.md) + [Rank1](../09-search-and-ranking/07_Rank1-Test-Time-Compute-Reranking-2025.md)) with **multi-turn query planning, reflection, and RL-trained tool search** (`Search-R1`, OpenAI/Gemini/Anthropic Deep Research).

---

## ⛓️ Connections & Further Reading
* **Underlying Search & Reranking Stack:** [DPR](../09-search-and-ranking/02_DPR-Dense-Passage-Retrieval-2020.md), [ColBERTv2](../09-search-and-ranking/04_ColBERTv2-Late-Interaction-2022.md), [Rank1 (2025)](../09-search-and-ranking/07_Rank1-Test-Time-Compute-Reranking-2025.md)
* **Parallel Multi-Agent Research Pattern:** [Multi-Agent & Computer-Use Agents](./06_Multi-Agent-and-Computer-Use-Agents-2023-2025.md)
* **Security Risk When Retrieving Untrusted Web Pages:** [Agent Safety & CaMeL](../11-ai-safety-guardrails-and-red-teaming/05_Agent-Safety-Prompt-Injection-and-CaMeL-2023-2025.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * Why is masking retrieved tokens from the policy gradient critical in `Search-R1`, and how does RL-trained search compare to prompt-engineered agentic RAG workflows?
* **Personal Insights:**
  * _(Add your notes here after reading)_
