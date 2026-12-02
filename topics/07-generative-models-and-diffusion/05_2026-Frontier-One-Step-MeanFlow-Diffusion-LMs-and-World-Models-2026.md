---
title: "2026 Frontier: One-Step MeanFlow, Few-Step Diffusion LMs & Feature-Space World Models (2026)"
authors: ["Zhengyang Geng", "J. Zico Kolter", "Kaiming He", "Amin Karimi Monsefi", "Apple ML Research", "et al."]
year: 2026
venue: "ICLR 2026 & arXiv (2025–2026)"
url: "https://arxiv.org/"
topic: "07-generative-models-and-diffusion"
reading_list: ["frontier-2026"]
status: "to-read"
tags: ["generative-models", "meanflow", "one-step-generation", "diffusion-language-models", "flow-matching", "world-models", "2026-frontier"]
---

# 2026 Frontier: One-Step MeanFlow, Few-Step Diffusion LMs & Feature-Space World Models (2026)

> **Key 2025–2026 Papers:** *Improved Mean Flows (iMF)* (Geng, Kolter, Kaiming He et al.) & *Rectified MeanFlow* | *FS-DFM: Few-Step Discrete Flow-Matching Language Models* (Apple ML Research, ICLR 2026) & *FlowLM* / *MoE-FM* | *FlowWM: Flow Matching in Feature Space for Stochastic World Modeling* (2026)

## 📌 Executive Summary
Following [DiT](./03_DiT-2023.md) and [SD3 Rectified Flow](./04_SD3-2024.md), **2026** generative modeling converged on **1-step to 8-step straight-path flow formulations** across **three modalities**: single-step high-fidelity images without distillation (**Improved MeanFlow**), parallel few-step non-autoregressive **Diffusion/Flow Language Models (`FS-DFM`)**, and stochastic visual **World Models (`FlowWM`)** operating directly in semantic vision feature spaces!

---

## 💡 Key 2026 Breakthroughs
* **Improved MeanFlow (`iMF`, Geng, Kolter, Kaiming He et al.) & Rectified MeanFlow:**
  * Rather than integrating instantaneous velocity over 20–50 ODE steps, **MeanFlow** models the *average velocity* across an entire time interval $[r, t]$, enabling **single-step (`1-NFE`) generation from scratch without teacher distillation**!
  * **iMF** stabilizes training by re-parameterizing instantaneous velocity via average velocity with flexible in-context CFG—achieving **1.72 FID on ImageNet $256 \times 256$ in 1 single function evaluation**! *Rectified MeanFlow* pairs single-step reflow straightening with MeanFlow to eliminate curved-trajectory optimization bottlenecks.
* **Few-Step Diffusion & Flow Language Models (`FS-DFM`, Apple ML Research, ICLR 2026; `FlowLM`; `MoE-FM`):**
  * Autoregressive LLMs decode strictly one token at a time; earlier discrete diffusion LMs needed 512–1,024 steps. **FS-DFM** explicitly conditions on step count so large parallel jumps land cleanly on the token simplex—matching 1,024-step baselines in **8 steps (128× speedup)**! *FlowLM* straightens pretrained diffusion LMs, and *MoE-FM* routes latent text vector fields through experts for massive non-autoregressive speedups.
* **FlowWM — Feature-Space Stochastic World Models (2026):**
  * Solves the classic world-model dilemma (pixel/VAE latents lose crisp perception; deterministic DINO predictors blur into blurry means) by running **stochastic Flow Matching directly in high-dimensional DINOv3 feature space**—preserving multimodal future uncertainty *and* razor-sharp downstream perception for robotics & autonomous driving!

---

## ⛓️ Connections & Further Reading
* **Foundations in This Topic:** [02 — LDM](./02_LDM-2022.md), [03 — DiT](./03_DiT-2023.md), [04 — SD3 Rectified Flow](./04_SD3-2024.md)
* **Embodied Perception Companion:** [Topic 04 — HALO & OmniAgent (ICML 2026)](../04-vision-speech-and-perception/07_2026-Frontier-Omni-Modal-Active-Perception-VLA-and-Speech-2026.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Personal Insights:**
  * _(Add your notes here after reading)_
