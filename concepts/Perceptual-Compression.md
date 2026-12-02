---
tags: ["concept", "autoencoder", "latent-space"]
---

# Perceptual Compression

## 📖 Definition
**Perceptual Compression** is the first stage of training in a Latent Diffusion Model (LDM). It involves training an autoencoder (consisting of an encoder $\mathcal{E}$ and a decoder $\mathcal{D}$) to map a high-dimensional image $x$ into a lower-dimensional latent space $z = \mathcal{E}(x)$, and then reconstruct it back as $\tilde{x} = \mathcal{D}(z) \approx x$.

The key goal of perceptual compression is to strip away high-frequency, imperceptible noise and statistical redundancies, leaving a clean, compact representation of semantic structure for the generative model to work with.

---

## ⚙️ How It Works

1. **Dimensionality Reduction:** An image $x \in \mathbb{R}^{H \times W \times 3}$ is projected to $z \in \mathbb{R}^{h \times w \times c}$, defined by a downsampling factor $f = H/h = W/w$. In Stable Diffusion, $f=8$ is typically used (e.g., $512 \times 512 \times 3$ becomes $64 \times 64 \times 4$).
2. **Hybrid Training Objective:** The autoencoder is trained using:
   * **Reconstruction Loss:** $L2$ pixel-space distance.
   * **Perceptual Loss:** Feature distance measured in VGG feature space to maintain crisp edges.
   * **Adversarial (GAN) Loss:** A patch-based discriminator forces reconstructions to avoid blurriness.
3. **Regularization:** To prevent the latent space from expanding to arbitrary variances and becoming poorly structured, two regularization methods are explored:
   * **KL-Regularization (KL-reg):** Adds a small Kullback-Leibler penalty against a standard normal distribution (similar to a VAE).
   * **VQ-Regularization (VQ-reg):** Uses a vector quantization layer within the decoder (similar to VQ-GAN).

---

## 🔗 Connections & Implementations

* **Introduction:** Implemented as a core contribution in [LDM-2022](../topics/07-generative-models-and-diffusion/02_LDM-2022.md) (Stable Diffusion).
* **Downstream Use:** Once trained, the weights of the autoencoder are frozen. The diffusion model (U-Net) is then trained purely in this latent space, reducing spatial processing costs by a factor of 64 ($8 \times 8$).
* **See also:** [Latent Diffusion](./Latent-Diffusion.md) for how generative denoising operates on these compressed latents.
