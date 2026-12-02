---
title: "Agent Memory Systems: MemGPT, A-MEM & Mem0"
authors: ["Charles Packer", "Vivian Fang", "Shishir G. Patil", "Kevin Lin", "Sarah Wooders", "Joseph E. Gonzalez", "Wujiang Xu", "Prateek Chhikara", "et al."]
year: 2025
venue: "arXiv (2023–2025)"
url: "https://arxiv.org/abs/2310.08560"
topic: "10-ai-agent-systems"
reading_list: ["ai-agent-systems"]
status: "to-read"
tags: ["agents", "memory", "memgpt", "letta", "a-mem", "mem0", "virtual-context", "knowledge-graph"]
---

# Agent Memory Systems: MemGPT, A-MEM & Mem0

> **Papers:** *MemGPT: Towards LLMs as Operating Systems* ([arXiv:2310.08560](https://arxiv.org/abs/2310.08560), Packer et al., UC Berkeley / Letta, 2023), *A-MEM: Agentic Memory for LLM Agents* ([arXiv:2502.12110](https://arxiv.org/abs/2502.12110), 2025), & *Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory* ([arXiv:2504.19413](https://arxiv.org/abs/2504.19413), 2025)

## 📌 Executive Summary
Even with 1M-token context windows, stuffing raw multi-week interaction logs into a prompt suffers from **context rot, quadratic latency/cost, and stale contradictions**. Modern agent memory systems borrow from operating systems and cognitive science—organizing memory into **Working Context (RAM)**, **Episodic / Semantic Long-Term Stores (Disk/Graph)**, and **Procedural Memory (Skills)**, while giving the agent explicit mechanisms to **add, update, consolidate, link, and forget** memories over time!

---

## 💡 Key Ideas & Core Contributions
* **MemGPT / Letta (OS Virtual Context Management, 2023):**
  * Treats the LLM context window like **CPU RAM** and external databases like **Disk**, equipping the agent with OS-style system calls (`core_memory_append`, `core_memory_replace`, `archival_memory_search`, `conversation_search`).
  * Uses **context-pressure interrupts** ("memory warning: 70% full") so the agent proactively summarizes and pages important facts out to archival storage before eviction!
* **A-MEM (Zettelkasten Self-Organizing Agentic Memory, 2025):**
  * Inspired by the **Zettelkasten** note-taking method, A-MEM avoids rigid fixed schemas: each new memory is enriched into an atomic note (keywords, tags, contextual summary) and **autonomously linked** to related historical notes—dynamically *updating* older memories' contexts as new knowledge arrives!
* **Mem0 (Scalable Production Memory & Graph Consolidation, 2025):**
  * Separates live conversation from an asynchronous **Extract → Consolidate (`ADD / UPDATE / DELETE / NOOP`)** pipeline that deduplicates facts, resolves contradictions (e.g., user changed cities or dietary preferences), and optionally maintains an entity–relation **Knowledge Graph** (`Mem0^g`)—slashing token usage by >90% and latency dramatically versus full-context baselines on LOCOMO!
* **RL-Trained Memory Management (`Memory-R1`, 2025):**
  * Moves beyond prompted heuristics by training a dedicated *Memory Manager* via outcome-driven RL to learn optimal `ADD / UPDATE / DELETE` policies directly from downstream QA accuracy.

---

## 🔗 Why It Matters Today
Memory is what turns a **stateless single-session chatbot** into a **persistent personal/enterprise collaborator** that remembers preferences, repository conventions, and past bug fixes across weeks without drowning the context window!

---

## ⛓️ Connections & Further Reading
* **Cognitive Roots:** [Generative Agents & Voyager (Episodic + Procedural Memory)](./03_Generative-Agents-and-Voyager-2023.md), [Neural Turing Machines](../05-memory-reasoning-and-graphs/01_Neural-Turing-Machines-2014.md)
* **Managing Working Context Inside Active Loops:** [SWE-agent, Context & Harness Engineering](./07_SWE-Agent-Context-and-Harness-Engineering-2024-2026.md)
* **Security Warning (Memory Poisoning):** [Agent Safety & CaMeL](../11-ai-safety-guardrails-and-red-teaming/05_Agent-Safety-Prompt-Injection-and-CaMeL-2023-2025.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * How should a production agent divide state across **in-context working notes** (`NOTES.md`), **episodic logs**, **semantic knowledge graphs** (`Mem0`), and **procedural skills** (`Voyager`)?
* **Personal Insights:**
  * _(Add your notes here after reading)_
