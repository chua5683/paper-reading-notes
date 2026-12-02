---
tags: ["concept", "attention", "conditioning", "transformers"]
---

# Cross-Attention

## 📖 Definition
**Cross-Attention** is the mathematical mechanism used to inject external conditioning information (such as text prompts, semantic segmentation maps, or depth maps) into a generative diffusion model. 

In Latent Diffusion Models (LDMs), cross-attention layers are integrated throughout the U-Net backbone, allowing the model to dynamically align intermediate latent representations with prompt embeddings during the reverse denoising process.

---

## ⚙️ How It Works

1. **Feature Projection:**
   * The U-Net's internal spatial feature maps are flattened and projected into a **Query** matrix $Q$:
     $$Q = W_Q^{(i)} \cdot \varphi_i(z_t)$$
   * The conditioning prompt $y$ is mapped using a pre-trained domain-specific encoder $\tau_\theta$ (e.g., CLIP for text) and projected into **Key** ($K$) and **Value** ($V$) matrices:
     $$K = W_K^{(i)} \cdot \tau_\theta(y), \quad V = W_V^{(i)} \cdot \tau_\theta(y)$$
2. **Attention Computation:** The scaled dot-product attention maps the query features to the prompt values:
   $$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{Q K^T}{\sqrt{d}}\right) V$$
   where $d$ represents the projection dimension.
3. **Synthesis Guidance:** This mapping allows the U-Net to pay specific attention to prompt words (e.g., "blue sky") when denoising corresponding spatial regions of the latent image.

---

## 🔗 Connections & Implementations

* **Core Integration:** Described as a major innovation in [LDM-2022](../topics/07-generative-models-and-diffusion/02_LDM-2022.md) (Stable Diffusion).
* **Text-to-Image Foundation:** Allows the seamless integration of pre-trained models like **CLIP** or **T5** as text encoders.
* **ControlNet:** Cross-attention layers are also the primary targets utilized by auxiliary models like **ControlNet** to influence spatial structure.
* **See also:** [Latent Diffusion](./Latent-Diffusion.md), [Classifier-Free Guidance](./Classifier-Free-Guidance.md), and [Attention Is All You Need](../topics/03-attention-and-transformers/02_Attention-Is-All-You-Need-2017.md).
