---
tags: ["syllabus", "reading-list", "curriculum"]
---

# Generative Diffusion Syllabus & Reading List

This page serves as a high-level syllabus and reading roadmap to guide your learning of generative diffusion architectures, starting from thermodynamics theory up to state-of-the-art flow-matching transformers.

---

## 🚦 Recommended Reading Pathway

If you want to study systematically, read these papers in this conceptual order:

1. **The Baseline: Denoising Diffusion Probabilistic Models (DDPM)**
   * *Status:* Stub summary below. Read first to grasp U-Net noise-prediction baseline.
2. **The Accelerator: Denoising Diffusion Implicit Models (DDIM)**
   * *Status:* Stub summary below. Learn how deterministic sampling achieves 20-50x speedups.
3. **The Conditioning: Classifier-Free Diffusion Guidance (CFG)**
   * *Status:* Read [Classifier-Free Guidance (CFG)](../concepts/Classifier-Free-Guidance.md) concept page to understand text-to-image steering.
4. **The Latent Jump:** [LDM-2022 (Stable Diffusion)](../topics/07-generative-models-and-diffusion/02_LDM-2022.md)
   * *Status:* **Fully Compiled.** Understand perceptual compression and cross-attention mechanisms.
5. **The Transformer Shift:** [DiT-2023 (Diffusion Transformers)](../topics/07-generative-models-and-diffusion/03_DiT-2023.md)
   * *Status:* **Fully Compiled.** Understand the scaling laws of shifting from U-Nets to ViT patches.
6. **The Current State-of-the-Art:** [SD3-2024 (Stable Diffusion 3)](../topics/07-generative-models-and-diffusion/04_SD3-2024.md)
   * *Status:* **Fully Compiled.** Understand MMDiT joint text-image sequences and Rectified Flow Matching.

---

## 📝 Reading Tracker & Paper Stubs

### 🧬 [ ] Sohl-Dickstein et al. (2015) — *Deep Unsupervised Learning using Nonequilibrium Thermodynamics*
* **Core Contribution:** The absolute pioneering concept. Frames generative learning as destroying data structure with a forward Markov chain (adding noise) and learning a reverse path to restore structure.
* **DOI:** [10.48550/arxiv.1503.03585](https://arxiv.org/abs/1503.03585)

### 📊 [ ] Ho et al. (2020) — *Denoising Diffusion Probabilistic Models (DDPM)*
* **Core Contribution:** The modern machine learning baseline. Simplifies the loss function to a simple $L2$ error predicting noise ($\epsilon$) and links diffusion models to score matching.
* **DOI:** [10.48550/arxiv.2006.11239](https://arxiv.org/abs/2006.11239)

### ⚡ [ ] Song et al. (2020) — *Denoising Diffusion Implicit Models (DDIM)*
* **Core Contribution:** Deterministic sampling. Breaks the Markov chain constraint, modeling a deterministic trajectory (ODE) that allows generating images in 20-50 steps instead of 1,000.
* **DOI:** [10.48550/arxiv.2010.02502](https://arxiv.org/abs/2010.02502)

### 🧮 [ ] Song et al. (2021) — *Score-Based Generative Modeling through Stochastic Differential Equations*
* **Core Contribution:** Unifies score matching and DDPM models under a continuous-time Stochastic Differential Equation (SDE) framework, enabling the use of advanced numerical ODE solvers.
* **DOI:** [10.48550/arxiv.2011.13456](https://arxiv.org/abs/2011.13456)

### 🚀 [ ] Dhariwal & Nichol (2021) — *Diffusion Models Beat GANs on Image Synthesis*
* **Core Contribution:** Outperforming GANs in image quality. Introduces **Classifier Guidance**, using gradients of an auxiliary classifier to scale sample fidelity.
* **DOI:** [10.48550/arxiv.2105.05233](https://arxiv.org/abs/2105.05233)

### 🎨 [x] Rombach et al. (2022) — *High-Resolution Image Synthesis with Latent Diffusion Models*
* **Core Review:** Read [LDM-2022 Note](../topics/07-generative-models-and-diffusion/02_LDM-2022.md).

### 🧩 [x] Peebles & Xie (2023) — *Scalable Diffusion Models with Transformers*
* **Core Review:** Read [DiT-2023 Note](../topics/07-generative-models-and-diffusion/03_DiT-2023.md).

### 🏆 [x] Esser et al. (2024) — *Scaling Rectified Flow Transformers for High-Resolution Image Synthesis*
* **Core Review:** Read [SD3-2024 Note](../topics/07-generative-models-and-diffusion/04_SD3-2024.md).
