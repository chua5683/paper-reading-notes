---
tags: ["history", "evolution", "transformers", "controlnet", "dit"]
---

# Post-LDM Developments (2022 - 2026)

Following the publication of the foundational **Latent Diffusion Models (LDM)** paper in CVPR 2022, the generative AI field entered a period of explosive, rapid evolution. This page maps the primary architectural breakthroughs, optimization paradigms, and state-of-the-art milestones that succeeded LDM.

---

## 🗺️ The Evolutionary Timeline at a Glance

```mermaid
timeline
    title Key Milestones Post-LDM (2022-2024)
    Late 2022 : Personalization (DreamBooth, Textual Inversion, LoRA)
    Early 2023 : Controllability (ControlNet)
    July 2023 : Parameter Scaling (SDXL)
    Late 2023 : The Transformer Shift (DiT)
    2023-2024 : Denoising to Flows (Flow Matching, SDE/ODE Distillation)
    Mid 2024 : Multimodal Transformers (SD3 & Flux.1)
```

---

## 🚀 1. The Personalization & Customization Era (Late 2022)
Prior to late 2022, steering a diffusion model to generate a specific person, custom character, or highly niche style required massive datasets and expensive retraining. Three papers solved this:
* **Textual Inversion** (Ankan et al., Aug 2022): Learns a new "pseudo-word" token embedding $\mathbf{v^*}$ in the CLIP text encoder while keeping the U-Net frozen. Highly portable (a small ~10KB file) but struggles with high-fidelity identity preservation.
* **DreamBooth** (Ruiz et al., Aug 2022): Fine-tunes the entire U-Net using a unique identifier (e.g., "a photo of a `sks` dog") combined with a prior preservation loss to prevent the model from forgetting what other dogs look like. Excels at identity preservation but is large (~2GB to 4GB) and prone to style-overfitting.
* **LoRA (Low-Rank Adaptation)** (originally Hu et al. for LLMs, applied to Stable Diffusion in late 2022): Injects low-rank decomposition matrices ($W = W_0 + B \cdot A$) into the attention layers of the U-Net. LoRA became the gold standard for efficient, modular training (yielding ~100MB files that can be combined dynamically at inference time).

---

## 🎨 2. Spatial Controllability: ControlNet (February 2023)
* **The Breakthrough:** *"Adding Conditional Control to Text-to-Image Diffusion Models"* (Zhang & Agrawala, 2023).
* **The Mechanism:** Before ControlNet, steering the spatial composition of an image (e.g., making a character strike a specific pose or aligning elements to a sketch) was purely a matter of trial-and-error prompting. ControlNet locks the original U-Net weights and creates a copy of the encoding layers. This copy is trained to ingest spatial controls (like Canny edges, depth maps, segmentation masks, or OpenPose skeletons) and injects its outputs back into the locked U-Net using "zero-convolution" layers.
* **Why it matters:** It bridged the gap between raw text prompting and professional design control, transforming diffusion models into active tools for commercial artists, architecture design, and UI layouts.

---

## 📊 3. Scaling Parameter Capacity: SDXL (July 2023)
* **The Breakthrough:** *"SDXL: Improving Latent Diffusion Models for High-Resolution Image Synthesis"* (Podell et al., 2023).
* **The Improvements:**
  * **Scale:** Increased the U-Net parameter count from ~860M (SD 1.5) to 2.6B.
  * **Dual Text Encoders:** Replaced the single CLIP text encoder with a dual structure combining **OpenCLIP-ViT/G** and **CLIP-ViT/L**, dramatically improving prompt alignment and vocabulary understanding.
  * **Micro-Conditioning:** Introduced conditioning based on image size and crop coordinates, preventing the model from generating cropped-off heads or blurry low-resolution upscales.

---

## 🧩 4. The U-Net to Transformer Shift: Diffusion Transformers (DiT) (2023)
* **The Breakthrough:** *"Scalable Diffusion Models with Transformers"* (Peebles & Xie, ICCV 2023).
* **The Improvements:**
  * Replaced the traditional convolutional U-Net backbone with a **Vision Transformer (ViT)** operating on patches of latents.
  * Demonstrated that diffusion performance scaled predictable and efficiently with compute (FLOPs), matching the scaling laws seen in Large Language Models (LLMs).
  * **Sora** (OpenAI's video generator) and all major state-of-the-art image generators built after 2023 adopted the DiT architecture.

---

## ⚡ 5. The Inference Speed Revolution (2023 - 2024)
Denoising traditionally required 20-50 steps using solvers like DDIM (2020) or DPMSolver. Several distillation techniques emerged to bypass this bottleneck:
* **Consistency Distillation (LCM):** Distills a pre-trained model into a "Latent Consistency Model," allowing high-fidelity generation in just **1 to 4 steps**.
* **Rectified Flow & Flow Matching:** Replaced traditional SDE/ODE diffusion schedules with a "straight-line" mathematical trajectory. By forcing the noise-to-image transition to follow a straight path, the solver can generate images in fewer steps with less truncation error.

---

## 🏆 6. Multimodal Transformers: SD3 & Flux.1 (2024)
The current state-of-the-art in open-weights image generation is represented by two model families that combine Flow Matching and Diffusion Transformers:
* **Stable Diffusion 3 (SD3)** (Stability AI, 2024): Utilizes a **Multimodal Diffusion Transformer (MMDiT)**. Unlike previous models where text and image latents were treated separately, MMDiT treats text tokens (from T5-XXL and dual CLIPs) and image latent patches symmetrically, allowing bidirectional feature flow. See [SD3-2024](../topics/07-generative-models-and-diffusion/04_SD3-2024.md).
* **Flux.1** (Black Forest Labs, August 2024): Created by the original research team behind Stable Diffusion 1.5 and LDM. Flux.1 is a **12B parameter flow-matching transformer**. It represents the current apex of open-source text-to-image synthesis, correcting historical weaknesses in rendering human hands, fine text legibility, and complex composition prompts.

---

## 🔗 Connections in This Repo
* Built directly on the latent manifold principles established in [LDM-2022](../topics/07-generative-models-and-diffusion/02_LDM-2022.md).
* Relies on the prompt steerability enabled by [Cross-Attention](./Cross-Attention.md).
* Leverages prompt scaling dynamics from [Classifier-Free Guidance](./Classifier-Free-Guidance.md).
* Transformer scaling backbone explored in [DiT-2023](../topics/07-generative-models-and-diffusion/03_DiT-2023.md).
