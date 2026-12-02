---
tags: ["concept", "conditioning", "sampling", "guidance"]
---

# Classifier-Free Guidance (CFG)

## 📖 Definition
**Classifier-Free Guidance (CFG)** is a mathematical sampling technique that dramatically improves an image generator's adherence to its conditioning prompt (such as a text prompt) without needing a separate, noisy classifier model.

CFG is the standard method used in **Stable Diffusion**, Midjourney, and DALL-E to control the balance between image fidelity (realism and visual clarity) and prompt alignment (how strictly the output matches the text).

---

## ⚙️ How It Works

During training, the model is trained jointly in a conditional and unconditional manner:
* With probability $p$ (typically 10-20%), the conditioning embedding $c$ is replaced with a null/empty vector $\emptyset$.
* The model learns to predict noise both conditionally, $\epsilon_\theta(z_t, c)$, and unconditionally, $\epsilon_\theta(z_t, \emptyset)$.

During sampling, the final predicted noise vector $\tilde{\epsilon}_\theta$ is extrapolated away from the unconditional prediction towards the conditional prediction by a **guidance scale** $w$:
$$\tilde{\epsilon}_\theta(z_t, c) = (1 + w)\epsilon_\theta(z_t, c) - w\epsilon_\theta(z_t, \emptyset)$$

### 📊 The Guidance Scale ($w$)
* **Low scale ($w = 1-3$):** High sample diversity, but the model may ignore details of the prompt.
* **Standard scale ($w = 7-8.5$):** The sweet spot for optimal prompt adherence and high image quality.
* **High scale ($w \ge 15$):** Severe color saturation, contrast boosting, and structural artifacts (the model over-optimizes for the prompt).

---

## 🔗 Connections & Implementations

* **Introduction:** First proposed in *Classifier-Free Diffusion Guidance* (Ho & Salimans, 2022).
* **Core Application:** Serves as the primary prompt scaling controller in [LDM-2022](../topics/07-generative-models-and-diffusion/02_LDM-2022.md) (Stable Diffusion) text-to-image pipelines.
* **See also:** [Cross-Attention Mechanism](./Cross-Attention.md) for how the conditioning $c$ is mathematically injected.
