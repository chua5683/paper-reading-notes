---
title: "CS231n: Convolutional Neural Networks for Visual Recognition"
authors: ["Andrej Karpathy", "Fei-Fei Li", "Justin Johnson", "Serena Yeung"]
year: 2015
venue: "Stanford University Course Notes"
url: "https://cs231n.github.io/"
topic: "04-vision-speech-and-perception"
reading_list: ["ilya-sutskever-30"]
status: "to-read"
tags: ["cs231n", "deep-learning-foundations", "backpropagation", "cnn", "optimization"]
---

# CS231n: Convolutional Neural Networks for Visual Recognition (Course Notes)

> **Resource:** [cs231n.github.io](https://cs231n.github.io/) | **Authors:** Andrej Karpathy, Fei-Fei Li, Justin Johnson et al. (Stanford) | **Reading List:** Ilya's Top 30 (#27)

## 📌 Executive Summary
Stanford's legendary CS231n course notes remain the single cleanest, most practical engineering textbook on deep learning fundamentals. Rather than treating neural nets as black boxes, the notes build deep intuition from linear classifiers and computational-graph backpropagation up through optimization dynamics, weight initialization, Batch Normalization, CNN design, and debugging training runs.

---

## 💡 Key Ideas & Core Contributions
* **Backpropagation as Local Gradient Routing:** Teaches backprop through computation graphs (add gates distribute gradients, max gates route gradients, multiply gates swap-and-scale)—essential for debugging gradient flow in any architecture.
* **Training Neural Networks (Parts 1–3):**
  * Activation functions (ReLU vs. sigmoid/tanh saturation and dead neurons).
  * Weight initialization (Xavier/Glorot & He/Kaiming variance scaling to preserve activation/gradient variance across depth).
  * Batch Normalization, Dropout, L2 weight decay, and gradient checking.
  * Optimizers (SGD + Momentum, Nesterov, RMSProp, Adam) and hyperparameter search (log-scale random search over grid search).
* **CNN Mechanics & Spatial Arithmetic:** Clear derivation of receptive fields, stride, padding, $1 \times 1$ convolutions, parameter vs. memory footprints (most memory lives in early spatial activations, most parameters in late FC layers).

---

## 🔗 Why It Matters for Modern LLMs & GenAI
Even in the Transformer era, 80% of deep learning debugging—initialization scaling, vanishing/exploding gradients, optimizer dynamics, learning-rate schedules, loss-curve diagnostics, and memory accounting—traces straight back to the core mental models taught in CS231n.

---

## ⛓️ Connections & Further Reading
* **Classic CNN Milestones:** [AlexNet](./02_AlexNet-2012.md), [ResNet](./03_ResNet-2015.md), [Identity Mappings in ResNets](./04_Identity-Mappings-in-ResNets-2016.md), [Dilated Convolutions](./05_Dilated-Convolutions-2015.md)
* **Companion by Karpathy:** [The Unreasonable Effectiveness of RNNs](../02-sequence-modeling-and-rnns/01_Unreasonable-Effectiveness-of-RNNs-2015.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Modules to Review:**
  * [ ] Backpropagation & computational graphs
  * [ ] Neural Networks Parts 1–3 (init, normalization, optimization, babysitting training)
  * [ ] CNN architectures & receptive fields
* **Personal Insights:**
  * _(Add your notes here after reading)_
