---
title: "Reflexion & Tree of Thoughts: Verbal RL and Deliberate Search"
authors: ["Noah Shinn", "Federico Cassano", "Edward Berman", "Ashwin Gopinath", "Karthik Narasimhan", "Shunyu Yao", "Dian Yu", "Jeffrey Zhao", "Izhak Shafran", "Thomas L. Griffiths", "Yuan Cao"]
year: 2023
venue: "NeurIPS 2023"
url: "https://arxiv.org/abs/2303.11366"
topic: "10-ai-agent-systems"
reading_list: ["ai-agent-systems"]
status: "to-read"
tags: ["agents", "reflexion", "tree-of-thoughts", "planning", "self-reflection", "search"]
---

# Reflexion & Tree of Thoughts: Verbal RL and Deliberate Search

> **Papers:** *Reflexion: Language Agents with Verbal Reinforcement Learning* ([arXiv:2303.11366](https://arxiv.org/abs/2303.11366), Shinn et al., NeurIPS 2023) & *Tree of Thoughts: Deliberate Problem Solving with Large Language Models* ([arXiv:2305.10601](https://arxiv.org/abs/2305.10601), Yao et al., NeurIPS 2023)

## 📌 Executive Summary
Vanilla ReAct acts greedily forward without backtracking or learning across failed attempts. These two NeurIPS 2023 papers introduced the two core **deliberate planning mechanisms** for LLM agents: **Reflexion** turns sparse environment pass/fail signals into **natural-language self-critiques** stored in episodic memory across retries ("verbal RL" without weight updates), while **Tree of Thoughts (ToT)** generalizes linear Chain-of-Thought into explicit **BFS/DFS lookahead search over reasoning branches**!

---

## 💡 Key Ideas & Core Contributions
* **Reflexion (Verbal Reinforcement Learning):**
  * Decomposes an agent into three roles: **Actor** (executes trajectory), **Evaluator** (scores outcome via unit tests, compiler, or LLM judge), and **Self-Reflection** (converts failure signals into concise verbal lessons like *"I off-by-one indexed the loop boundary"*).
  * Appends verbal reflections to a sliding **episodic memory buffer** for the next trial—boosting HumanEval coding pass@1 to 91% and dramatically improving ALFWorld and HotpotQA without updating a single weight!
* **Tree of Thoughts (Deliberate Search over Reasoning States):**
  * Frames problem solving as search over a tree where each node is a coherent intermediate *thought*.
  * Uses the LLM itself as both **thought generator** (proposing candidate next steps) and **value heuristic** (scoring states as *sure / maybe / impossible*), combined with classic **BFS or DFS with backtracking**—lifting Game of 24 accuracy from 4% (CoT) to 74%!

---

## 🔗 Why It Matters Today
Reflexion's `act → run deterministic tests → reflect on error → retry` pattern is the backbone of every modern **autonomous coding agent** and **harness verification loop**! Meanwhile, Tree of Thoughts directly foreshadowed **test-time compute scaling** (best-of-$N$, MCTS, and RL-internalized backtracking inside o1 / DeepSeek-R1 reasoning chains).

---

## ⛓️ Connections & Further Reading
* **Foundation Loop:** [ReAct & Toolformer](./01_ReAct-and-Toolformer-2022-2023.md)
* **Skill Libraries & Persistent Memory:** [Generative Agents & Voyager](./03_Generative-Agents-and-Voyager-2023.md), [Agent Memory Systems](./05_Agent-Memory-MemGPT-A-MEM-and-Mem0-2023-2025.md)
* **Production Feedback Loops:** [SWE-agent, Context & Harness Engineering](./07_SWE-Agent-Context-and-Harness-Engineering-2024-2026.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * Why does Reflexion succeed strongly when backed by *deterministic verifiers* (unit tests, compilers) yet frequently fail or hallucinate corrections when relying purely on LLM self-critique without external feedback?
* **Personal Insights:**
  * _(Add your notes here after reading)_
