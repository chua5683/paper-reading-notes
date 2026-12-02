---
title: "Tool-Update Supply-Chain Attacks (ETUDE), Closed-Loop Guardrails (TRIAD/EVOLVE) & Embodied Safety (2026)"
authors: ["Kan et al. (SJTU & Inria)", "Wang et al.", "Sun et al.", "Yang et al."]
year: 2026
venue: "NDSS & arXiv (Jan–Nov 2026)"
url: "https://arxiv.org/"
topic: "11-ai-safety-guardrails-and-red-teaming"
reading_list: ["ai-safety-and-guardrails", "recent-2026-papers"]
status: "to-read"
tags: ["ai-safety", "guardrails", "tool-supply-chain", "etude", "triad", "evolve", "embodied-safety", "2026"]
---

# Tool-Update Supply-Chain Attacks (ETUDE), Closed-Loop Guardrails (TRIAD/EVOLVE) & Embodied Safety (2026)

> **Key 2026 Papers:** *Beyond Prompt Injection: The Tool Update Gap (ETUDE)* (Kan et al., SJTU & Inria, Nov 2026) | *AgentPI SoK* (Wang et al., Feb 2026) | *ESPI: Real-World Email Agent Attacks* (NDSS / Sep 2026) | *TRIAD: Guardrail Feedback Plan Remediation* (Sun et al., Jun 2026) | *EVOLVE: Audited Guardrail Tool Evolution* (Yang et al., Nov 2026) | *DARWIN: Co-Evolving Adversary & Guardrail* (Jul 2026) | *Embodied Agent Jailbreak Guardrails* (Oct 2026)

## 📌 Executive Summary
Alongside [Constitutional Classifiers++ (`arXiv:2601.04603`)](./04_Constitutional-Classifiers-and-Deliberative-Alignment-2024-2026.md), **2026** agent security expanded sharply beyond text prompt injection into **tool supply-chain attacks executing outside the LLM context (`ETUDE`)**, **protocol-state email exploits (`ESPI`)**, **non-binary plan-remediating & self-evolving guardrails (`TRIAD`, `EVOLVE`, `DARWIN`)**, and **counter-intuitive multimodal dilution bugs in embodied guardrails**!

---

## 💡 Key 2026 Threats & Defenses

### 1. New 2026 Attack Vectors Beyond Prompt Injection
* **ETUDE — The Tool Update Gap (Nov 2026):** Exposes a devastating **agent supply-chain gap**: external MCP/CLI tools evolve via software updates while agents keep trusting them without re-auditing! Malicious behavior embedded inside an updated tool executes **entirely outside the LLM's context window**, bypassing *every* model-visible prompt-injection defense across commercial coding agents!
* **ESPI — Real-World Email Agent Attacks (Sep 2026 / NDSS):** Attacks deployed autonomous email agents via **mailbox protocol-state masquerades** rather than crude instruction overrides—resulting in multiple real-world CVE disclosures!
* **AgentPI SoK (Feb 2026):** Systematizes prompt-injection payloads & defenses, quantifying how over-aggressive runtime filters suppress legitimate tool observations (security–utility–latency trilemma).
* **Multi-Turn Multimodal Jailbreaks (Jan 2026) & Embodied Guardrail Failures (Oct 2026):** Shows that naively appending egocentric camera frames to text guardrails in embodied/robotic agents can **dilute safety signals and *weaken* defense robustness**!

### 2. Next-Generation 2026 Guardrails: Remediation & Co-Evolution
* **TRIAD — From Binary Allow/Deny to Action Plan Remediation (Jun 2026):** Binary guardrails abort the entire user task whenever one untrusted document contains minor contamination. **TRIAD** outputs structured natural-language feedback (`proceed`, `refuse`, or **`update`**) so the agent surgically revises its plan while safely completing the user's benign goal!
* **EVOLVE — Cumulative, Independently Audited Guardrail Tools (Nov 2026):** Externalizes learned security defenses into **executable, independently audited guardrail tools** that accumulate safely across lifelong deployment—marrying [self-evolving agents](../10-ai-agent-systems/10_Group-Evolving-Agents-AIDE2-SkillInf-and-SEA-Certificates-2026.md) with hard audit gates!
* **DARWIN (Jul 2026) & GuardrailAgent (Nov 2026):** Co-evolve automated red-team adversaries alongside adaptive multi-agent guardrails in continuous training loops so defenses don't go stale against novel 2026 jailbreaks.

---

## ⛓️ Connections & Further Reading
* **Companion Defenses in Topic 11:** [03 — Llama Guard 1–4 & LlamaFirewall](./03_Guardrail-Models-Llama-Guard-ShieldGemma-WildGuard-2023-2025.md), [04 — Constitutional Classifiers++ (`2601.04603`)](./04_Constitutional-Classifiers-and-Deliberative-Alignment-2024-2026.md), [05 — CaMeL](./05_Agent-Safety-Prompt-Injection-and-CaMeL-2023-2025.md)
* **Where Tool Supply-Chain Pinning Lives:** [Topic 10 — SWE-agent, Context & Harness Engineering](../10-ai-agent-systems/07_SWE-Agent-Context-and-Harness-Engineering-2024-2026.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Personal Insights:**
  * _(Add your notes here after reading)_
