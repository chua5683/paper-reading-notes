---
title: "SWE-agent, Context Engineering & Harness Engineering (2024–2026)"
authors: ["John Yang", "Carlos E. Jimenez", "Shunyu Yao", "Karthik R. Narasimhan", "Anthropic Engineering", "OpenAI Engineering"]
year: 2026
venue: "NeurIPS 2024 & Frontier Lab Engineering Blogs (2024–2026)"
url: "https://arxiv.org/abs/2405.15793"
topic: "10-ai-agent-systems"
reading_list: ["ai-agent-systems"]
status: "to-read"
tags: ["agents", "harness-engineering", "context-engineering", "swe-agent", "aci", "mcp", "coding-agents"]
---

# SWE-agent, Context Engineering & Harness Engineering (2024–2026)

> **Key Sources:** *SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering* ([arXiv:2405.15793](https://arxiv.org/abs/2405.15793), Yang et al., NeurIPS 2024) | Anthropic: [*Building Effective Agents*](https://www.anthropic.com/engineering/building-effective-agents) (Dec 2024) & [*Effective Context Engineering for AI Agents*](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) (2025) | OpenAI: *Harness Engineering* (2026) | [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## 📌 Executive Summary
The defining engineering realization of 2024–2026 is summarized by one equation:
$$\text{Agent} = \text{Model} + \text{Harness}$$
Holding the exact same LLM constant, redesigning its **Agent-Computer Interface (ACI)**, **context management**, and **deterministic verification harness** routinely produces **2x–3x reliability jumps**—larger than waiting for the next model generation! This note synthesizes the lineage from **SWE-agent's ACI**, through **Anthropic's Context Engineering & MCP**, to **OpenAI's 2026 Harness Engineering** paradigm.

---

## 💡 Key Ideas & Core Contributions

### 1. SWE-agent & Agent-Computer Interfaces (ACI, NeurIPS 2024)
* **The Insight:** Raw Linux shells (`bash`, `sed`, unbounded `cat`) were designed for humans, not LLMs! Unbounded outputs flood context windows, and raw string patching causes syntax errors.
* **ACI Design Principles:** Giving the agent **purpose-built, concise, linted tools**—100-line windowed file viewer, bounded search results (max 50 matches), and an `edit` tool that **automatically runs a syntax linter and rejects malformed edits immediately**—nearly doubled SWE-bench resolution rate over raw bash!

### 2. Anthropic: *Building Effective Agents* & *Effective Context Engineering* (2024–2025)
* **Workflows vs. Autonomous Agents:** Start with the simplest composable workflow (Prompt Chaining, Routing, Parallelization, Orchestrator–Workers, Evaluator–Optimizer) and only add open-ended agent autonomy when the task truly demands unpredictable multi-step exploration.
* **Fighting "Context Rot":** Attention degrades as context fills with stale tool logs. Effective context engineering applies four tactics:
  1. **Just-in-Time Retrieval:** Keep lightweight pointers (file paths, tool schemas) instead of pre-loading giant blobs; load details only when needed.
  2. **Compaction:** Summarize old tool outputs and completed trajectories while preserving key decisions and unresolved errors.
  3. **Structured External Note-Taking:** Maintain persistent scratchpads/plans (`NOTES.md`, checklists) outside the chat window so long-horizon agents survive context resets!
  4. **Subagent Context Isolation:** Offload noisy search/exploration to subagents that return only a clean distilled summary.
* **Model Context Protocol (MCP):** Standardized the "USB-C port for AI tools"—decoupling tool/data servers from individual agent harnesses.

### 3. OpenAI & Industry: *Harness Engineering* (2026)
* **From Prompting to Environment Design:** Popularized after OpenAI detailed shipping a production codebase with zero hand-written code via autonomous coding agents—proving the engineer's leverage moves from writing implementation lines to **designing the harness**!
* **Core Pillars of a Production Agent Harness:**
  * **Repo-as-System-of-Record:** Concise root instruction maps (`AGENTS.md` / `CLAUDE.md`) pointing to progressive-disclosure docs rather than monolithic 20-page prompts.
  * **Mechanical, Deterministic Feedback Loops:** Fast type-checkers, custom architectural linters, unit/integration test suites, and visual/browser verifiers whose crisp error messages automatically drive self-correction!
  * **Permission Boundaries & Execution Hooks:** Deterministic pre/post-tool hooks enforcing sandboxing, blocking destructive commands, and preventing secret leaks regardless of model mistakes.
  * **Eval-Driven Harness Iteration:** Inspecting failure traces to distinguish *model capability gaps* from *missing tools, ambiguous docs, or weak verifier feedback*.

---

## 🔗 Why It Matters Today
**Harness Engineering** is the practical software-engineering discipline of the agent era: knowing how to design crisp tools, manage context budgets, build fast deterministic verifiers, and instrument trace evaluations matters just as much as understanding Transformers!

---

## ⛓️ Connections & Further Reading
* **Agent Loop & Reflection Roots:** [ReAct & Toolformer](./01_ReAct-and-Toolformer-2022-2023.md), [Reflexion & Tree of Thoughts](./02_Reflexion-and-Tree-of-Thoughts-2023.md)
* **Memory & Multi-Agent Context Patterns:** [Agent Memory Systems](./05_Agent-Memory-MemGPT-A-MEM-and-Mem0-2023-2025.md), [Multi-Agent & Computer-Use Agents](./06_Multi-Agent-and-Computer-Use-Agents-2023-2025.md)
* **Security Inside the Harness:** [Agent Safety, Prompt Injection & CaMeL](../11-ai-safety-guardrails-and-red-teaming/05_Agent-Safety-Prompt-Injection-and-CaMeL-2023-2025.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * What makes a tool interface "LLM-friendly" (ACI), and how should error messages be formatted to maximize self-recovery?
  * When an agent fails on a task, how do you diagnose whether to fix the *prompt/context*, the *tools/linters*, or the *verifier*?
* **Personal Insights:**
  * _(Add your notes here after reading)_
