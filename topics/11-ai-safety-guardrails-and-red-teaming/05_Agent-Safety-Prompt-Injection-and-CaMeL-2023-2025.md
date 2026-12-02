---
title: "AI Agent Safety: Indirect Prompt Injection, Instruction Hierarchy, AgentDojo & CaMeL"
authors: ["Kai Greshake", "Eric Wallace", "Edoardo Debenedetti", "Ilia Shumailov", "Nicholas Carlini", "Florian Tramèr", "et al."]
year: 2025
venue: "AISec 2023, NeurIPS 2024 & arXiv (2025)"
url: "https://arxiv.org/abs/2503.18813"
topic: "11-ai-safety-guardrails-and-red-teaming"
reading_list: ["ai-safety-and-guardrails"]
status: "to-read"
tags: ["agents", "ai-safety", "security", "prompt-injection", "camel", "instruction-hierarchy", "agentdojo", "sandboxing"]
---

# AI Agent Safety: Indirect Prompt Injection, Instruction Hierarchy, AgentDojo & CaMeL

> **Papers:** *Indirect Prompt Injection* ([arXiv:2302.12173](https://arxiv.org/abs/2302.12173), Greshake et al., 2023), *The Instruction Hierarchy* ([arXiv:2404.13208](https://arxiv.org/abs/2404.13208), Wallace et al., OpenAI, 2024), *AgentDojo* ([arXiv:2406.13352](https://arxiv.org/abs/2406.13352), Debenedetti et al., ETH Zurich, NeurIPS 2024), & *CaMeL: Defeating Prompt Injections by Design* ([arXiv:2503.18813](https://arxiv.org/abs/2503.18813), Debenedetti, Carlini, Tramèr et al., Google DeepMind & ETH Zurich, 2025)

## 📌 Executive Summary
Once an LLM gains **tools, private data access, and exposure to untrusted external content** (Simon Willison's **"Lethal Trifecta"**), a single malicious instruction hidden inside a webpage, email, calendar invite, or GitHub issue can hijack the agent into exfiltrating secrets or running destructive commands! This note traces the evolution of agentic security from discovering **Indirect Prompt Injection (2023)**, to probabilistic model training (**Instruction Hierarchy, 2024**), to **architectural, provable system-level security by design (Google DeepMind's CaMeL, 2025)**!

---

## 💡 Key Ideas & Core Contributions
* **Indirect Prompt Injection (Greshake et al., 2023):**
  * Showed that because LLMs concatenate trusted instructions and untrusted retrieved data into one flat token stream (the **confused deputy / code-vs-data** problem, analogous to SQL injection!), attackers don't need direct chat access—they simply plant hidden payloads in web pages, emails, or RAG documents!
* **The Instruction Hierarchy (OpenAI, 2024):**
  * Defines an explicit privilege lattice (`System Prompt > User Message > Tool Outputs / Untrusted Data`) and trains the LLM via synthetic adversarial dialogues to ignore instructions embedded in lower-privilege tool outputs.
  * *Strength & Limit:* Substantially raises robustness against naive attacks, **but remains probabilistic**—adaptive jailbreaks and novel injections can still bypass model-only defenses!
* **AgentDojo (Dynamic Security Benchmark, NeurIPS 2024):**
  * Provides 97 realistic multi-step agent tasks (Workspace email/Drive, Slack, Banking, Travel) paired with 629 security attack test cases—enabling rigorous measurement of the **Utility vs. Security trade-off**!
* **CaMeL: Defeating Prompt Injections by Design (Google DeepMind / ETH Zurich, 2025):**
  * Treats prompt injection as a **classic systems security & information-flow control problem** rather than hoping the LLM behaves!
  * **Dual-LLM Control/Data Segregation:**
    1. **Privileged LLM (P-LLM):** Sees *only* the trusted user query (never untrusted external text!) and compiles an explicit Python-like **control-flow execution plan**.
    2. **Quarantined LLM (Q-LLM):** Has **zero tool access** and is used solely to parse/extract structured data fields from untrusted emails/webpages into tagged data variables!
  * **Capability-Based Security Policies:** Every variable carries provenance metadata (capabilities tracking who can read/receive it). A deterministic interpreter enforces security policies before any side-effecting tool executes (e.g., blocking an email send if the recipient address was tainted by untrusted data)—solving **67% of AgentDojo tasks with provable immunity** against control-flow hijacking!

---

## 🔗 Why It Matters Today
In production agent harnesses, **defense-in-depth** requires combining all four layers:
1. **Model alignment** (Instruction Hierarchy & refusal training),
2. **OS/Network sandboxing** (container/seatbelt isolation, least-privilege credentials, human-in-the-loop approval for external side effects),
3. **Architectural control/data separation** (`CaMeL` / deterministic policy hooks), and
4. **Continuous red-teaming** (`AgentDojo`-style dynamic evals).

---

## ⛓️ Connections & Further Reading
* **External Guardrail Classifiers & Firewalls:** [Guardrail Models & Agent Firewalls (Llama Guard, LlamaFirewall, ShieldGemma, WildGuard, NeMo)](./03_Guardrail-Models-Llama-Guard-ShieldGemma-WildGuard-2023-2025.md)
* **Frontier Universal Jailbreak & Reasoning Defenses:** [Constitutional Classifiers++ & Deliberative Alignment (2024–2026)](./04_Constitutional-Classifiers-and-Deliberative-Alignment-2024-2026.md)
* **Where Security Hooks Live:** [SWE-agent, Context & Harness Engineering](../10-ai-agent-systems/07_SWE-Agent-Context-and-Harness-Engineering-2024-2026.md)
* **High-Risk Attack Surfaces:** [Agentic RAG](../10-ai-agent-systems/04_Agentic-RAG-Self-RAG-CRAG-and-Search-R1-2023-2025.md), [Agent Memory Systems (Memory Poisoning)](../10-ai-agent-systems/05_Agent-Memory-MemGPT-A-MEM-and-Mem0-2023-2025.md), [Computer-Use Agents](../10-ai-agent-systems/06_Multi-Agent-and-Computer-Use-Agents-2023-2025.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * What tasks *cannot* be expressed cleanly in CaMeL's static control-flow separation (e.g., open-ended web browsing where untrusted page content legitimately determines which link to click next), and how do sandboxing + capability policies handle those?
* **Personal Insights:**
  * _(Add your notes here after reading)_
