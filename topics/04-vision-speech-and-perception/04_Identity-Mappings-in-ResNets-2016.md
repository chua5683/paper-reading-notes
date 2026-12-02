---
title: "Identity Mappings in Deep Residual Networks"
authors: ["Kaiming He", "Xiangyu Zhang", "Shaoqing Ren", "Jian Sun"]
year: 2016
venue: "ECCV 2016"
url: "https://arxiv.org/abs/1603.05027"
topic: "04-vision-speech-and-perception"
reading_list: ["ilya-sutskever-30"]
status: "to-read"
tags: ["resnet", "pre-activation", "gradient-flow", "optimization", "residual-stream"]
---

# Identity Mappings in Deep Residual Networks (ResNet v2)

> **Paper:** [arXiv:1603.05027](https://arxiv.org/abs/1603.05027) | **Authors:** Kaiming He, Xiangyu Zhang, Shaoqing Ren, Jian Sun (2016) | **Reading List:** Ilya's Top 30 (#16)

## 📌 Executive Summary
A masterclass in architectural ablation and gradient-flow mathematics. Following up on [ResNet](./03_ResNet-2015.md), He et al. analyze *why* skip connections work so well and prove that keeping both the skip connection and the post-addition path as **pure, unobstructed identity mappings**—by moving BatchNorm and ReLU *before* the convolutions (**pre-activation**)—enables clean direct gradient propagation from the final layer to any early layer, making 1,001-layer networks easy to optimize.

---

## 💡 Key Ideas & Core Contributions
* **Pure Identity Propagation:** When $x_{l+1} = x_l + \mathcal{F}(x_l, \mathcal{W}_l)$ has no activation or scaling on the main path, forward and backward signals telescope cleanly across arbitrary depth $L$:
  $$x_L = x_l + \sum_{i=l}^{L-1} \mathcal{F}(x_i, \mathcal{W}_i), \qquad \frac{\partial \mathcal{E}}{\partial x_l} = \frac{\partial \mathcal{E}}{\partial x_L} \left(1 + \frac{\partial}{\partial x_l} \sum_{i=l}^{L-1} \mathcal{F}(x_i, \mathcal{W}_i)\right)$$
* **Why Non-Identity Shortcuts Hurt:** Empirically tests constant scaling, gating, $1 \times 1$ shortcut convolutions, and dropout on the skip branch—every single one degrades optimization compared to a clean identity path!
* **Pre-Activation Residual Unit (`BN → ReLU → Conv → BN → ReLU → Conv`):** Moves the post-addition ReLU inside the residual branch so the skip highway stays completely clean and unbounded, improving both optimization speed and generalization.

---

## 🔗 Why It Matters for Modern LLMs & GenAI
This paper is the **exact theoretical ancestor of Pre-LN Transformers** (used in GPT-2, GPT-3, Llama, Claude, Gemini)! Moving LayerNorm/RMSNorm from *after* the residual addition (Post-LN in original Vaswani 2017) to *before* the attention/MLP sublayer (Pre-LN) creates the exact unobstructed identity residual stream proven optimal here, stabilizing training of 100+ layer LLMs.

---

## ⛓️ Connections & Further Reading
* **Predecessor:** [Deep Residual Learning for Image Recognition (ResNet)](./03_ResNet-2015.md)
* **Direct Parallel in LLMs:** [Attention Is All You Need](../03-attention-and-transformers/02_Attention-Is-All-You-Need-2017.md), [GPT-3](../06-scaling-systems-and-llms/03_GPT-3-Few-Shot-Learners-2020.md)
* **Parallel Principle in RNNs:** [Recurrent Neural Network Regularization](../02-sequence-modeling-and-rnns/03_RNN-Regularization-2014.md) (don't corrupt the highway!)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * How does the gradient equation $\frac{\partial \mathcal{E}}{\partial x_l}$ directly justify why modern LLMs use Pre-RMSNorm instead of Post-LayerNorm?
* **Personal Insights:**
  * _(Add your notes here after reading)_
