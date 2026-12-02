---
title: "Multi-Agent Orchestration & Computer-Use Agents: AutoGen, OSWorld & Multi-Agent Research"
authors: ["Qingyun Wu", "Gagan Bansal", "Jieyu Zhang", "Yiran Wu", "Beibin Li", "Erkang Zhu", "Tianbao Xie", "Danyang Zhang", "Jixuan Chen", "Anthropic Engineering", "et al."]
year: 2025
venue: "COLM 2024, NeurIPS 2024 & Industry Engineering Blog (2025)"
url: "https://arxiv.org/abs/2308.08155"
topic: "10-ai-agent-systems"
reading_list: ["ai-agent-systems"]
status: "to-read"
tags: ["agents", "multi-agent", "autogen", "osworld", "computer-use", "orchestration"]
---

# Multi-Agent Orchestration & Computer-Use Agents: AutoGen, OSWorld & Multi-Agent Research

> **Papers & Blogs:** *AutoGen* ([arXiv:2308.08155](https://arxiv.org/abs/2308.08155), Wu et al., Microsoft, 2023), *OSWorld* ([arXiv:2404.07972](https://arxiv.org/abs/2404.07972), Xie et al., NeurIPS 2024), & Anthropic Engineering: *How We Built Our Multi-Agent Research System* ([anthropic.com/engineering](https://www.anthropic.com/engineering/multi-agent-research-system), 2025)

## 📌 Executive Summary
When single-agent loops hit context limits or need to operate real desktop/web software, two major directions emerged: **Multi-Agent Orchestration** (splitting work across specialized parallel agents with isolated contexts) and **Multimodal Computer-Use Agents** (operating real GUIs, browsers, and operating systems via screenshots, mouse clicks, and keyboard actions). Together with Anthropic's 2025 production post-mortem, these works clarify *when* multi-agent architectures deliver huge wins—and when they backfire!

---

## 💡 Key Ideas & Core Contributions
* **AutoGen (Programmable Multi-Agent Conversations, 2023):**
  * Unified human-in-the-loop oversight, code execution sandboxes, and specialized LLM personas (Planner, Coder, Critic, Executor) as customizable conversational agents passing structured messages.
* **OSWorld (Real Operating-System Computer-Use Benchmark, NeurIPS 2024):**
  * Replaced toy synthetic HTML environments with **369 real-world tasks inside live Ubuntu, Windows, and macOS VMs** spanning Chrome, VS Code, LibreOffice, GIMP, and bash—revealing a massive gap between human performance (~72%) and early multimodal GUI agents (~12%), driving rapid progress in Computer-Use models (Claude Computer Use, OpenAI Operator/CUA, UI-TARS).
* **Anthropic's Production Multi-Agent Research Architecture (2025):**
  * Uses an **Orchestrator–Worker** pattern: a Lead Agent decomposes a research query, spawns parallel **Subagents** that each explore distinct angles in their own **clean, isolated context windows**, and synthesizes compressed findings!
  * **Critical Production Trade-Offs Discovered:**
    * **Why Multi-Agent Wins:** Acts as **context compression & parallel exploration**—excelling on breadth-first research where raw search results would overflow one context window (outperforming single-agent Opus by ~90% on internal research evals).
    * **The Hidden Cost:** Multi-agent systems consume **~15x more tokens** than chat and perform *worse* than a single agent on tightly coupled coding tasks requiring shared local state!
    * **Prompting & Tool Engineering Lessons:** Teach the orchestrator explicit scaling rules (1 agent for simple lookups, 3–10 for complex comparisons), clear task boundaries/output schemas, and end-state evaluation rather than rigid trajectory matching.

---

## 🔗 Why It Matters Today
Separates hype from engineering reality: use **subagents primarily for context isolation and parallel read-heavy fan-out** (search, codebase exploration, review), while keeping tightly coupled editing inside a single cohesive agent loop!

---

## ⛓️ Connections & Further Reading
* **Harness & Context Discipline:** [SWE-agent, Context & Harness Engineering](./07_SWE-Agent-Context-and-Harness-Engineering-2024-2026.md)
* **Search & Research Subagents:** [Agentic RAG: Self-RAG, CRAG & Search-R1](./04_Agentic-RAG-Self-RAG-CRAG-and-Search-R1-2023-2025.md)
* **Security Surface of GUI/Browser Agents:** [Agent Safety & CaMeL](../11-ai-safety-guardrails-and-red-teaming/05_Agent-Safety-Prompt-Injection-and-CaMeL-2023-2025.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * How do you decide between a single agent with strong context compaction vs. an Orchestrator–Subagent architecture for a given workflow?
* **Personal Insights:**
  * _(Add your notes here after reading)_
