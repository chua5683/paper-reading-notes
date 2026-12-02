---
tags: ["concept", "diffusion", "latent-space", "mathematics"]
---

# Latent Diffusion

## 📖 Definition
**Latent Diffusion** is the process of training and sampling a denoising diffusion probabilistic model entirely within a low-dimensional latent manifold, rather than on the high-dimensional raw pixel grid.

By performing diffusion in the latent space $z = \mathcal{E}(x)$, the generative model focuses its learning capacity on the semantic layout and structural composition of the data, dramatically reducing the computational resources (both memory and GPU hours) required to train and sample high-resolution images.

---

## ⚙️ How It Works

1. **Latent Space Mapping:** During training, raw images $x$ are mapped to latents $z = \mathcal{E}(x)$ using a pre-trained, frozen encoder.
2. **Forward Noise Addition:** Gaussian noise is added to the latent representation:
   $$z_t = \sqrt{\bar{\alpha}_t}z_0 + \sqrt{1 - \bar{\alpha}_t}\epsilon, \quad \epsilon \sim \mathcal{N}(0, I)$$
3. **Denoising Objective:** A U-Net backbone $\epsilon_\theta$ is trained to predict the noise injected into the latent vector:
   $$\mathcal{L}_{\text{LDM}}(\theta) = \mathbb{E}_{z_0, \epsilon, t} \left[ \| \epsilon - \epsilon_\theta(z_t, t) \|^2 \right]$$
4. **Conditional Denoising:** When conditioning inputs $y$ (like text prompt embeddings) are present, they are mapped into the latent process via cross-attention mechanisms:
   $$\mathcal{L}_{\text{LDM-cond}}(\theta) = \mathbb{E}_{z_0, \epsilon, y, t} \left[ \| \epsilon - \epsilon_\theta(z_t, t, \tau_\theta(y)) \|^2 \right]$$
   where $\tau_\theta(y)$ is a domain-specific text encoder (e.g., CLIP).

---

## 🔗 Connections & Implementations

* **Core Architecture:** Introduced in [LDM-2022](../topics/07-generative-models-and-diffusion/02_LDM-2022.md) (Stable Diffusion).
* **Speed Ups:** Because the latent space has a smaller spatial dimension (e.g., $64 \times 64$ instead of $512 \times 512$), sampling using deterministic schemes like DDIM (2020) can generate highly detailed images in fractions of a second on standard consumer GPUs.
* **Predecessors:** Inherits the core mathematical formulation of DDPM (2020).
* **See also:** [Perceptual Compression](./Perceptual-Compression.md) (stage-1 autoencoder) and [Cross-Attention Mechanism](./Cross-Attention.md) (conditioning).
