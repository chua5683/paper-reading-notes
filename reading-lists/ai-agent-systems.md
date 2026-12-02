---
tags: ["reading-list", "ai-agents", "react", "agentic-rag", "memory", "harness-engineering", "ai-safety"]
---

# AI Agent Systems — End-to-End Reading List (2022–2026)

A structured curriculum covering the full stack of modern autonomous AI agents—from foundational reasoning-and-tool loops to Agentic RAG, long-term memory, Context & Harness Engineering, and architectural security against prompt injection.

> **Start with the Big Picture:** [🗺️ Evolution of AI Agent Systems](../topics/11-ai-agent-systems/EVOLUTION.md)

---

## 🚦 Suggested Study Pathway

1. **Core Agent Loop & Planning:** `ReAct & Toolformer` → `Reflexion & Tree of Thoughts` → `Generative Agents & Voyager`.
2. **Dynamic Retrieval & Persistent Memory:** `Self-RAG / CRAG / Search-R1` → `MemGPT / A-MEM / Mem0`.
3. **Production Systems & Harnesses:** `SWE-agent ACI`, Anthropic's `Building Effective Agents` & `Context Engineering`, OpenAI's `Harness Engineering`, and `Multi-Agent / OSWorld`.
4. **Security & Sandboxing:** `Indirect Prompt Injection` → `Instruction Hierarchy` → `AgentDojo` → `CaMeL`.

---

## ✅ Complete AI Agent Systems Checklist (12 Thematic Modules)

### 1. Foundations: Tool Use, Reflection & Skill Libraries
* [ ] Yao et al. (ICLR 2023) & Schick et al. (NeurIPS 2023) — *[ReAct & Toolformer: Synergizing Reasoning, Acting, and Tool Use](../topics/11-ai-agent-systems/ReAct-and-Toolformer-2022-2023.md)* ([arXiv:2210.03629](https://arxiv.org/abs/2210.03629) / [arXiv:2302.04761](https://arxiv.org/abs/2302.04761))
* [ ] Shinn et al. & Yao et al. (NeurIPS 2023) — *[Reflexion & Tree of Thoughts: Verbal RL and Deliberate Search](../topics/11-ai-agent-systems/Reflexion-and-Tree-of-Thoughts-2023.md)* ([arXiv:2303.11366](https://arxiv.org/abs/2303.11366) / [arXiv:2305.10601](https://arxiv.org/abs/2305.10601))
* [ ] Park et al. (UIST 2023) & Wang et al. (2023) — *[Generative Agents & Voyager: Episodic Memory Streams and Executable Skill Libraries](../topics/11-ai-agent-systems/Generative-Agents-and-Voyager-2023.md)* ([arXiv:2304.03442](https://arxiv.org/abs/2304.03442) / [arXiv:2305.16291](https://arxiv.org/abs/2305.16291))

### 2. Agentic RAG & Persistent Memory
* [ ] Asai et al. (2023), Yan et al. (2024) & Jin et al. (2025) — *[Agentic RAG: Self-RAG, CRAG & Search-R1](../topics/11-ai-agent-systems/Agentic-RAG-Self-RAG-CRAG-and-Search-R1-2023-2025.md)* ([arXiv:2310.11511](https://arxiv.org/abs/2310.11511) / [arXiv:2401.15884](https://arxiv.org/abs/2401.15884) / [arXiv:2503.09516](https://arxiv.org/abs/2503.09516))
* [ ] Packer et al. (2023), Xu et al. (2025) & Chhikara et al. (2025) — *[Agent Memory Systems: MemGPT, A-MEM & Mem0](../topics/11-ai-agent-systems/Agent-Memory-MemGPT-A-MEM-and-Mem0-2023-2025.md)* ([arXiv:2310.08560](https://arxiv.org/abs/2310.08560) / [arXiv:2502.12110](https://arxiv.org/abs/2502.12110) / [arXiv:2504.19413](https://arxiv.org/abs/2504.19413))

### 3. Production Orchestration, Context & Harness Engineering
* [ ] Wu et al. (2023), Xie et al. (2024) & Anthropic (2025) — *[Multi-Agent Orchestration & Computer-Use Agents: AutoGen, OSWorld & Multi-Agent Research](../topics/11-ai-agent-systems/Multi-Agent-and-Computer-Use-Agents-2023-2025.md)* ([arXiv:2308.08155](https://arxiv.org/abs/2308.08155) / [arXiv:2404.07972](https://arxiv.org/abs/2404.07972))
* [ ] Yang et al. (2024), Anthropic (2024–25) & OpenAI (2026) — *[SWE-agent, Context Engineering & Harness Engineering (2024–2026)](../topics/11-ai-agent-systems/SWE-Agent-Context-and-Harness-Engineering-2024-2026.md)* ([arXiv:2405.15793](https://arxiv.org/abs/2405.15793))

### 4. AI Agent Safety, Guardrails & Prompt-Injection Defense
* [ ] Greshake et al. (2023), Wallace et al. (2024) & Debenedetti, Carlini, Tramèr et al. (2024–25) — *[AI Agent Safety: Indirect Prompt Injection, Instruction Hierarchy, AgentDojo & CaMeL](../topics/11-ai-agent-systems/Agent-Safety-Prompt-Injection-and-CaMeL-2023-2025.md)* ([arXiv:2302.12173](https://arxiv.org/abs/2302.12173) / [arXiv:2404.13208](https://arxiv.org/abs/2404.13208) / [arXiv:2406.13352](https://arxiv.org/abs/2406.13352) / [arXiv:2503.18813](https://arxiv.org/abs/2503.18813))
* [ ] Meta PurpleLlama, Google DeepMind, AllenAI & NVIDIA (2023–25) — *[Guardrail Models & Agent Firewalls: Llama Guard 1–4, LlamaFirewall, ShieldGemma 1–2, WildGuard & NeMo](../topics/11-ai-agent-systems/Guardrail-Models-Llama-Guard-ShieldGemma-WildGuard-2023-2025.md)* ([arXiv:2312.06674](https://arxiv.org/abs/2312.06674) / [arXiv:2505.03574](https://arxiv.org/abs/2505.03574) / [arXiv:2407.21772](https://arxiv.org/abs/2407.21772) / [arXiv:2504.01081](https://arxiv.org/abs/2504.01081))
* [ ] Anthropic & OpenAI (2024–26) — *[Frontier Safety Defenses: Constitutional Classifiers, Constitutional Classifiers++ & Deliberative Alignment](../topics/11-ai-agent-systems/Constitutional-Classifiers-and-Deliberative-Alignment-2024-2026.md)* ([arXiv:2501.18837](https://arxiv.org/abs/2501.18837) / [arXiv:2601.04603](https://arxiv.org/abs/2601.04603) / [arXiv:2412.16339](https://arxiv.org/abs/2412.16339))

### 5. Adversarial Red-Teaming, Multimodal Attacks & Harmful-Request Benchmarks
* [ ] Wei, Zou, Carlini, Nasr, Andriushchenko, Russinovich & Tramèr (2023–25) — *[Adaptive, Universal & Multi-Turn Jailbreak Attacks: Jailbroken, GCG, Many-Shot, Crescendo & The Attacker Moves Second](../topics/11-ai-agent-systems/Adaptive-and-Multi-Turn-Jailbreak-Attacks-2023-2025.md)* ([arXiv:2307.15043](https://arxiv.org/abs/2307.15043) / [arXiv:2404.02151](https://arxiv.org/abs/2404.02151) / [arXiv:2510.09023](https://arxiv.org/abs/2510.09023))
* [ ] Carlini, Qi, Gong, Mazeika, Souly & Röttger (2023–25) — *[Multimodal Attacks & Harmful-Request / Over-Refusal Benchmarks: FigStep, MM-SafetyBench, HarmBench, StrongREJECT, JailbreakBench & XSTest](../topics/11-ai-agent-systems/Multimodal-Attacks-and-Harmful-Request-Benchmarks-2023-2025.md)* ([arXiv:2306.15447](https://arxiv.org/abs/2306.15447) / [arXiv:2402.04249](https://arxiv.org/abs/2402.04249) / [arXiv:2402.10260](https://arxiv.org/abs/2402.10260) / [arXiv:2308.01263](https://arxiv.org/abs/2308.01263))

---

[← Back to Repository Home](../README.md)
