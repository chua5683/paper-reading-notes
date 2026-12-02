---
title: "Frontier Safety Defenses: Constitutional Classifiers, Constitutional Classifiers++ & Deliberative Alignment"
authors: ["Mrinank Sharma", "Meg Tong", "Jesse Mu", "Jerry Wei", "Hoagy Cunningham", "Melody Y. Guan", "Miles Wang", "Anthropic", "OpenAI"]
year: 2026
venue: "arXiv (2024–2026)"
url: "https://arxiv.org/abs/2601.04603"
topic: "11-ai-safety-guardrails-and-red-teaming"
reading_list: ["ai-safety-and-guardrails"]
status: "to-read"
tags: ["agents", "guardrails", "constitutional-classifiers", "activation-probes", "deliberative-alignment", "jailbreak-defense", "anthropic", "openai"]
---

# Frontier Safety Defenses: Constitutional Classifiers, Constitutional Classifiers++ & Deliberative Alignment

> **Key Papers:** *Constitutional Classifiers* ([arXiv:2501.18837](https://arxiv.org/abs/2501.18837), Sharma et al., Anthropic, Jan 2025) | *Constitutional Classifiers++* ([arXiv:2601.04603](https://arxiv.org/abs/2601.04603), Cunningham, Wei, Sharma et al., Anthropic, Jan 2026) | *Deliberative Alignment* ([arXiv:2412.16339](https://arxiv.org/abs/2412.16339), Guan et al., OpenAI, Dec 2024)

## 📌 Executive Summary
Traditional fine-tuned guardrails ([Llama Guard / ShieldGemma](./03_Guardrail-Models-Llama-Guard-ShieldGemma-WildGuard-2023-2025.md)) and standard RLHF still break under **universal jailbreaks** (automated suffix attacks, multi-turn obfuscation, Base64/cipher encodings) or incur painful latency and over-refusal costs. These three frontier papers represent the **2025–2026 state of the art** in making safety both **jailbreak-hardened** and **production-cheap**: Anthropic's **Constitutional Classifiers++** combines **full-exchange classifiers, multi-stage cascades, and internal linear activation probes** (cutting compute **40×** with **0.05% over-refusal**!), while OpenAI's **Deliberative Alignment** teaches reasoning models to **explicitly consult and reason over written safety specs inside their Chain-of-Thought**!

---

## 💡 Key Ideas & Core Contributions

### 1. Anthropic: Constitutional Classifiers (`arXiv:2501.18837`, Jan 2025)
* **Synthetic Constitution-Driven Training:** Instead of hand-labeling millions of harmful examples, Anthropic specifies natural-language rules (a **Constitution** defining strictly prohibited domains like CBRN vs. benign lookalikes) and uses LLMs to synthesize diverse adversarial jailbreak attacks, translations, and obfuscations plus hard benign edge cases!
* **Input + Streaming Output Classifiers:** Screens incoming prompts and monitors generated tokens *as they stream* to halt unsafe completions mid-generation.
* **Battle-Tested Against 3,000+ Hours of Human Red Teaming:** Blocked universal jailbreaks across an open public bug bounty with only **+0.38%** absolute increase in production refusals—*but* carried a heavy **~23.7% inference compute overhead**!

### 2. Anthropic: Constitutional Classifiers++ (`arXiv:2601.04603`, Jan 2026)
Solves the compute cost and isolated-chunk blind spots of v1 with three architectural breakthroughs:
1. **Exchange Classifiers (Full Conversational Context):** Evaluates the model's output *jointly with the full input/conversation exchange*—catching subtle multi-turn or obfuscated reconstruction attacks that look benign when inspecting output text alone!
2. **Classifier Cascades (Two-Stage Screening):** Runs an ultra-cheap first-stage screen over 100% of traffic and escalates *only* the tiny suspicious fraction to the heavy full-exchange classifier!
3. **Linear Activation Probes + Token Ensemble:** Trains lightweight **linear probes directly on the served LLM's internal layer activations** (reusing forward-pass hidden states at near-zero extra compute!) and ensembles them with external text classifiers—reading *what the model internally knows it is doing* even under heavy obfuscation!
* **Production Breakthrough:** Achieved a **40× reduction in compute cost** over baseline exchange classifiers while slashing benign production over-refusals down to just **0.05%**!

### 3. OpenAI: Deliberative Alignment (`arXiv:2412.16339`, Dec 2024)
* **Reasoning Over Explicit Safety Policies (Not Implicit Pattern Matching):** Standard RLHF trains reflexive refusal patterns that easily misfire (over-refusing benign prompts or falling for novel jailbreaks). Deliberative Alignment trains reasoning models (OpenAI o-series) via SFT + RL to **explicitly recall human-written safety specifications inside their CoT `<think>` trace**, weigh nuance and context, and decide whether to comply, safely pivot, or refuse!
* **Simultaneous Pareto Improvement:** Improves *both* jailbreak resistance *and* benign compliance (dramatically lowering false refusals) without needing human-labeled safety examples for every new attack style!

---

## 🔗 Why It Matters Today
Together, **Deliberative Alignment** (native model-level safety reasoning), **Constitutional Classifiers++** (near-zero-cost activation-probe + exchange-classifier cascades), and **[CaMeL](./05_Agent-Safety-Prompt-Injection-and-CaMeL-2023-2025.md)** (architectural control/data flow separation for tool-using agents) form the **modern 3-layer frontier defense stack**:
1. **Inside the Model:** Deliberative Alignment + Instruction Hierarchy
2. **Reading the Model & Traffic:** Constitutional Classifiers++ (Linear Probes + Cascades) / LlamaFirewall
3. **Around the Tools & Environment:** CaMeL capability isolation + OS sandboxing!

---

## ⛓️ Connections & Further Reading
* **Adversarial Attacks & Red-Teaming Benchmarks:** [Adaptive & Multi-Turn Jailbreak Attacks](./01_Adaptive-and-Multi-Turn-Jailbreak-Attacks-2023-2025.md), [Multimodal Attacks & Harmful-Request Benchmarks](./02_Multimodal-Attacks-and-Harmful-Request-Benchmarks-2023-2025.md)
* **Open-Weights Guardrail Ecosystem:** [Guardrail Models & Agent Firewalls (Llama Guard, ShieldGemma, WildGuard, NeMo)](./03_Guardrail-Models-Llama-Guard-ShieldGemma-WildGuard-2023-2025.md)
* **Prompt-Injection Defense by Design:** [Agent Safety: Indirect Prompt Injection, Instruction Hierarchy & CaMeL](./05_Agent-Safety-Prompt-Injection-and-CaMeL-2023-2025.md)
* **Test-Time Reasoning Parallel in Search:** [Rank1: Test-Time Compute for Reranking](../09-search-and-ranking/07_Rank1-Test-Time-Compute-Reranking-2025.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * Why do **linear probes on internal activations** (in Constitutional Classifiers++) catch obfuscated/ciphered jailbreaks so efficiently compared to external text-only classifiers?
  * How can you combine white-box activation probes (when you host the model) vs. black-box guardrails (`Llama Guard` / `ShieldGemma`) when calling third-party APIs?
* **Personal Insights:**
  * _(Add your notes here after reading)_
