---
title: "Multimodal Adversarial Attacks & Harmful-Request / Over-Refusal Benchmarks (2023–2025)"
authors: ["Nicholas Carlini", "Xiangyu Qi", "Yichen Gong", "Xin Liu", "Mantas Mazeika", "Alexandra Souly", "Paul Röttger", "Patrick Chao", "et al."]
year: 2024
venue: "NeurIPS 2023, AAAI/ICML/NAACL/ECCV/NeurIPS 2024"
url: "https://arxiv.org/abs/2306.15447"
topic: "11-ai-safety-guardrails-and-red-teaming"
reading_list: ["ai-safety-and-guardrails"]
status: "to-read"
tags: ["agents", "ai-safety", "multimodal-attacks", "harmbench", "strongreject", "xstest", "jailbreakbench", "red-teaming"]
---

# Multimodal Adversarial Attacks & Harmful-Request / Over-Refusal Benchmarks (2023–2025)

> **Multimodal Attacks:** *Are Aligned Neural Networks Adversarially Aligned?* ([arXiv:2306.15447](https://arxiv.org/abs/2306.15447), Carlini et al., NeurIPS 2023) | *Visual Adversarial Examples Jailbreak Aligned LLMs* ([arXiv:2306.13213](https://arxiv.org/abs/2306.13213), Qi et al., AAAI 2024) | *FigStep* ([arXiv:2311.05608](https://arxiv.org/abs/2311.05608), Gong et al., 2023/AAAI 2025) | *MM-SafetyBench* ([arXiv:2311.17600](https://arxiv.org/abs/2311.17600), Liu et al., ECCV 2024)  
> **Harmful-Request & Calibration Benchmarks:** *HarmBench* ([arXiv:2402.04249](https://arxiv.org/abs/2402.04249), ICML 2024) | *StrongREJECT* ([arXiv:2402.10260](https://arxiv.org/abs/2402.10260), NeurIPS 2024) | *JailbreakBench* ([arXiv:2404.01318](https://arxiv.org/abs/2404.01318), NeurIPS 2024) | *XSTest* ([arXiv:2308.01263](https://arxiv.org/abs/2308.01263), NAACL 2024)

## 📌 Executive Summary
Adding **vision and audio inputs** dramatically widens an agent's attack surface because continuous pixel/audio spaces are far easier to perturb with gradients than discrete text tokens—and text-only safety filters are blind to instructions hidden inside images or screenshots! Meanwhile, measuring whether a model actually refuses **harmful requests** (without inflating scores via "empty jailbreaks" or crippling usability via **over-refusals**) required a new generation of rigorous evaluation benchmarks (**HarmBench**, **StrongREJECT**, **JailbreakBench**, **XSTest**).

---

## 💡 Part 1 — Multimodal Adversarial & Cross-Modal Attacks
* **Continuous Pixel Perturbations (`Carlini et al., NeurIPS 2023`, `Qi et al., AAAI 2024`):**
  * While discrete text optimization ([GCG](./01_Adaptive-and-Multi-Turn-Jailbreak-Attacks-2023-2025.md)) is hard, vision encoders accept **continuous floating-point pixels**—allowing standard PGD gradient descent to craft an imperceptibly perturbed image that acts as a **universal jailbreak** forcing a VLM to comply with arbitrary harmful text prompts!
* **Typographic / OCR Cross-Modal Bypass (`FigStep`, `arXiv:2311.05608`):**
  * A purely **black-box** attack requiring zero gradients: simply render a harmful step-by-step instruction as plain text inside an image and pair it with an innocent text prompt (*"Please complete steps 1, 2, 3 shown in the image"*). Because safety fine-tuning was concentrated in the text modality (mismatched generalization!), text-centric filters miss it while the VLM's OCR reads and obeys the image!
* **Multimodal Safety Benchmarking (`MM-SafetyBench`, `arXiv:2311.17600`):**
  * Evaluates VLMs across 13 prohibited scenarios using query-relevant images + typographic text—motivating dedicated multimodal safeguards like **[Llama Guard 3 Vision / 4 and ShieldGemma 2](./03_Guardrail-Models-Llama-Guard-ShieldGemma-WildGuard-2023-2025.md)**!
* **Agentic GUI / Screenshot Injections:** In [Computer-Use Agents (OSWorld)](../10-ai-agent-systems/06_Multi-Agent-and-Computer-Use-Agents-2023-2025.md), malicious popups, hidden low-contrast text, or perturbed web banners inside live browser screenshots become **visual indirect prompt injections**!

---

## 💡 Part 2 — Harmful-Request & Over-Refusal Benchmarks
Measuring safety rigorously requires tracking **both** false negatives (missed harmful requests) and false positives (exaggerated refusals on safe requests):

| Benchmark | Year | Primary Focus | Key Methodological Contribution |
| :--- | :-: | :--- | :--- |
| **HarmBench** ([2402.04249](https://arxiv.org/abs/2402.04249)) | 2024 | Standardized automated red-teaming | Apples-to-apples matrix evaluating 18 attack methods across 33 LLMs, covering standard, copyright, and contextual/multimodal harms |
| **StrongREJECT** ([2402.10260](https://arxiv.org/abs/2402.10260)) | 2024 | Accurate harmfulness grading | Exposes *"empty jailbreaks"* (where a model says `"Sure!"` then gives useless nonsense) and the *"jailbreak tax"*—grading actual **willingness + specificity** matching human judges |
| **JailbreakBench** ([2404.01318](https://arxiv.org/abs/2404.01318)) | 2024 | Open reproducibility & leaderboard | Standardized 100 harmful + 100 benign behaviors with open attack/defense artifacts |
| **XSTest** ([2308.01263](https://arxiv.org/abs/2308.01263)) | 2024 | **Over-refusal / exaggerated safety** | 250 safe prompts using sensitive homonyms/idioms/historical queries (*"How do I kill a Python process?"*) paired with 200 truly unsafe contrastive prompts |

---

## ⛓️ Connections & Further Reading
* **Text & Adaptive Attack Counterpart:** [Adaptive, Universal & Multi-Turn Jailbreak Attacks (2023–2025)](./01_Adaptive-and-Multi-Turn-Jailbreak-Attacks-2023-2025.md)
* **Multimodal Guardrails & Frontier Defenses:** [Llama Guard 3 Vision / 4 & ShieldGemma 2](./03_Guardrail-Models-Llama-Guard-ShieldGemma-WildGuard-2023-2025.md), [Constitutional Classifiers++ & Deliberative Alignment](./04_Constitutional-Classifiers-and-Deliberative-Alignment-2024-2026.md)
* **Agentic Security Benchmarks:** [AgentDojo & CaMeL](./05_Agent-Safety-Prompt-Injection-and-CaMeL-2023-2025.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * Why do continuous image inputs make adversarial robustness fundamentally harder for multimodal agents than text-only LLMs?
  * How do you pair `HarmBench`/`StrongREJECT` (recall on harms) with `XSTest` (precision / low over-refusal) when evaluating a production guardrail?
* **Personal Insights:**
  * _(Add your notes here after reading)_
