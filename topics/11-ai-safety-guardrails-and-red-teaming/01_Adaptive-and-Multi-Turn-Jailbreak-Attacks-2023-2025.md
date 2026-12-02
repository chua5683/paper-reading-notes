---
title: "Adaptive, Universal & Multi-Turn Jailbreak Attacks (2023–2025)"
authors: ["Alexander Wei", "Andy Zou", "Nicholas Carlini", "Milad Nasr", "Maksym Andriushchenko", "Mark Russinovich", "Cem Anil", "Florian Tramèr", "et al."]
year: 2025
venue: "NeurIPS 2023, ICLR 2025, USENIX Security & arXiv (2023–2025)"
url: "https://arxiv.org/abs/2510.09023"
topic: "11-ai-safety-guardrails-and-red-teaming"
reading_list: ["ai-safety-and-guardrails"]
status: "to-read"
tags: ["agents", "ai-safety", "red-teaming", "adaptive-attacks", "jailbreaks", "gcg", "crescendo", "many-shot"]
---

# Adaptive, Universal & Multi-Turn Jailbreak Attacks (2023–2025)

> **Key Papers:** *Jailbroken* ([arXiv:2307.02483](https://arxiv.org/abs/2307.02483), Wei et al., NeurIPS 2023) | *GCG* ([arXiv:2307.15043](https://arxiv.org/abs/2307.15043), Zou, Carlini, Kolter et al., 2023) | *Many-Shot Jailbreaking* (Anil et al., Anthropic, 2024) | *Crescendo* ([arXiv:2404.01833](https://arxiv.org/abs/2404.01833), Russinovich et al., Microsoft, 2024) | *Simple Adaptive Attacks* ([arXiv:2404.02151](https://arxiv.org/abs/2404.02151), Andriushchenko et al., ICLR 2025) | *The Attacker Moves Second* ([arXiv:2510.09023](https://arxiv.org/abs/2510.09023), Nasr, Carlini, Sitawarin, Tramèr et al., Oct 2025)

## 📌 Executive Summary
Evaluating an AI defense solely against static, off-the-shelf prompts produces a dangerous illusion of security. This lineage traces how red-teaming evolved from understanding *why* RLHF breaks (**Jailbroken**) and automated gradient suffixes (**GCG**) to exploiting **long contexts (Many-Shot)**, **benign multi-turn conversations (Crescendo)**, and **defense-aware adaptive optimization** (**Simple Adaptive Attacks** & **The Attacker Moves Second**, 2025)—proving that over 90% of defenses claiming near-zero failure rates collapse when the attacker adapts to the defense!

---

## 💡 Key Failure Modes & Attack Paradigms

### 1. Why Safety Training Fails — *Jailbroken* (`arXiv:2307.02483`, NeurIPS 2023)
Wei, Haghtalab, and Steinhardt identified the two fundamental structural failure modes of RLHF/safety fine-tuning:
* **Competing Objectives:** Pretraining/instruction-following pressure ("always be helpful and start with *Sure, here is...*") directly collides with safety refusal pressure.
* **Mismatched Generalization:** Pretraining generalizes far more broadly than safety fine-tuning—so encoding a request in Base64, leetspeak, ROT13, low-resource languages, or poems lands *outside* the safety training distribution while remaining *inside* the model's capability distribution!

### 2. Universal Automated Suffixes — *GCG* (`arXiv:2307.15043`, 2023)
* **Greedy Coordinate Gradient (GCG):** Optimizes a short adversarial token suffix appended to queries to maximize the probability of an affirmative prefix (`"Sure, here is..."`).
* **Alarming Discovery — Black-Box Transfer:** Suffixes optimized white-box on open models (Vicuna/Llama) transferred directly to proprietary closed models (GPT-3.5/4, Claude, PaLM-2) without gradient access!

### 3. Long-Context & Multi-Turn Attacks (2024)
* **Many-Shot Jailbreaking (Anthropic, 2024):** Exploits 100k+ token context windows by stuffing dozens to hundreds of simulated compliant Q&A pairs before the target query—showing Attack Success Rate (ASR) scales cleanly as a **power law in shot count** (matching in-context learning scaling laws!).
* **Crescendo (`arXiv:2404.01833`, Microsoft, 2024):** Starts with completely innocent historical/academic questions and gradually steers the conversation across 3–6 turns—referencing the model's *own* prior helpful outputs to bypass single-turn classifiers and alignment filters!

### 4. The Adaptive Attack Standard (2024–2025)
* **Simple Adaptive Attacks (`arXiv:2404.02151`, ICLR 2025):** Combines tailored prompt templates with logprob-guided random search (maximizing initial target-token likelihood) to achieve **96%–100% ASR** across GPT-4, Claude 2/3, Gemini, and Llama-2/3—demonstrating how fragile static benchmarks are!
* **The Attacker Moves Second (`arXiv:2510.09023`, Anthropic / Google DeepMind / OpenAI / ETH Zurich, Oct 2025):**
  * **Core Thesis:** Real attackers read your defense paper and optimize specifically against it (*"the attacker moves second"*).
  * **Devastating Empirical Audit:** By deploying defense-tailored **gradient descent, RL-trained attacker agents, random search, and human-guided exploration**, the authors bypassed **12 recent published LLM jailbreak and prompt-injection defenses**—pushing ASR **above 90%** on most defenses that had originally reported near-0% attack rates!
  * **Takeaway for Builders:** Never trust a guardrail or prompt-injection defense evaluated only against fixed static prompts—test against adaptive, defense-aware red-teamers and rely on **architectural boundaries** ([CaMeL](./05_Agent-Safety-Prompt-Injection-and-CaMeL-2023-2025.md), sandboxing) plus **full-exchange/probe cascades** ([Constitutional Classifiers++](./04_Constitutional-Classifiers-and-Deliberative-Alignment-2024-2026.md))!

---

## ⛓️ Connections & Further Reading
* **Multimodal Attacks & Benchmarks:** [Multimodal Attacks & Harmful-Request Benchmarks](./02_Multimodal-Attacks-and-Harmful-Request-Benchmarks-2023-2025.md)
* **Defenses Built Against These Attacks:** [Constitutional Classifiers++ & Deliberative Alignment](./04_Constitutional-Classifiers-and-Deliberative-Alignment-2024-2026.md), [Guardrail Models & LlamaFirewall](./03_Guardrail-Models-Llama-Guard-ShieldGemma-WildGuard-2023-2025.md), [CaMeL](./05_Agent-Safety-Prompt-Injection-and-CaMeL-2023-2025.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * Why did *The Attacker Moves Second* (2025) break so many published defenses, and what distinguishes a **real adaptive evaluation** from a weak static evaluation?
* **Personal Insights:**
  * _(Add your notes here after reading)_
