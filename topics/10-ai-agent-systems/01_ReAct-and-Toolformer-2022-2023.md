---
title: "ReAct & Toolformer: Synergizing Reasoning, Acting, and Tool Use"
authors: ["Shunyu Yao", "Jeffrey Zhao", "Dian Yu", "Nan Du", "Izhak Shafran", "Karthik Narasimhan", "Yuan Cao", "Timo Schick", "et al."]
year: 2023
venue: "ICLR 2023 & NeurIPS 2023"
url: "https://arxiv.org/abs/2210.03629"
topic: "10-ai-agent-systems"
reading_list: ["ai-agent-systems"]
status: "to-read"
tags: ["agents", "react", "toolformer", "tool-use", "reasoning", "function-calling"]
---

# ReAct & Toolformer: Synergizing Reasoning, Acting, and Tool Use

> **Papers:** *ReAct: Synergizing Reasoning and Acting in Language Models* ([arXiv:2210.03629](https://arxiv.org/abs/2210.03629), Yao et al., ICLR 2023) & *Toolformer: Language Models Can Teach Themselves to Use Tools* ([arXiv:2302.04761](https://arxiv.org/abs/2302.04761), Schick et al., Meta AI, NeurIPS 2023)

## 📌 Executive Summary
These two foundational papers established the **core loop of every modern AI agent**. **ReAct** proved that interleaving verbal reasoning traces (`Thought`) with external tool actions (`Action` $\to$ `Observation`) solves both pure Chain-of-Thought's hallucination problem and pure action-only agents' lack of planning. **Toolformer** then showed that LLMs don't need brittle prompt hacks to call tools—they can **self-supervisedly learn when and how to invoke APIs** whenever tool outputs reduce next-token prediction loss!

---

## 💡 Key Ideas & Core Contributions
* **The ReAct Loop (`Thought → Action → Observation`):**
  * Pure Chain-of-Thought (CoT) is a closed book—it hallucinates facts and propagates errors without environment feedback.
  * Pure Acting (Act-only) cannot decompose goals, track progress, or recover from unexpected tool errors.
  * Interleaving `Thought` (updating working plans & exception handling) with `Action` (calling Wikipedia search, APIs, shell commands) grounds reasoning in live external observations—outperforming CoT and Act-only on HotpotQA, Fever, ALFWorld, and WebShop.
* **Self-Supervised Tool Discovery (Toolformer):**
  * Samples candidate API calls (calculator, QA, search, calendar, translation) inside raw pretraining text, executes them, and **keeps only API calls that strictly lower the language model's cross-entropy loss** on future tokens!
  * Fine-tunes the model on this self-filtered dataset so a 6.7B GPT-J model learns zero-shot tool use outperforming much larger GPT-3 baselines on arithmetic and factual QA.

---

## 🔗 Why It Matters Today
Every modern agent runtime—from Claude Code, Codex, and Cursor to enterprise tool-calling APIs—runs a **ReAct-style `think → call tool → observe → repeat` loop** backed by native RL/SFT function calling (the direct industrial descendant of Toolformer).

---

## ⛓️ Connections & Further Reading
* **Next Step (Planning & Self-Critique):** [Reflexion & Tree of Thoughts (2023)](./02_Reflexion-and-Tree-of-Thoughts-2023.md)
* **Production Evolution of the Agent Loop:** [SWE-agent, Context & Harness Engineering (2024–2026)](./07_SWE-Agent-Context-and-Harness-Engineering-2024-2026.md)
* **Retrieval-Specific Loop:** [Agentic RAG: Self-RAG, CRAG & Search-R1](./04_Agentic-RAG-Self-RAG-CRAG-and-Search-R1-2023-2025.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * When does a simple single-pass ReAct loop fail (e.g., long-horizon context rot, looping on errors), and how do modern harnesses fix it?
* **Personal Insights:**
  * _(Add your notes here after reading)_
