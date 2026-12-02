---
title: "ImageNet Classification with Deep Convolutional Neural Networks"
authors: ["Alex Krizhevsky", "Ilya Sutskever", "Geoffrey E. Hinton"]
year: 2012
venue: "NeurIPS 2012"
url: "https://papers.nips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html"
topic: "04-vision-speech-and-perception"
reading_list: ["ilya-sutskever-30"]
status: "to-read"
tags: ["alexnet", "cnn", "imagenet", "gpu-computing", "relu", "dropout"]
---

# ImageNet Classification with Deep Convolutional Neural Networks (AlexNet)

> **Paper:** [NeurIPS 2012](https://papers.nips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) | **Authors:** Alex Krizhevsky, Ilya Sutskever, Geoffrey E. Hinton (2012) | **Reading List:** Ilya's Top 30 (#8)

## 📌 Executive Summary
The "Big Bang" moment of modern deep learning. By training a 60M-parameter, 8-layer CNN across two GTX 580 GPUs on 1.2M ImageNet images, Krizhevsky, Sutskever, and Hinton slashed top-5 error from ~26% down to **15.3%**, decisively proving that **big data + GPU compute + deep end-to-end learned representations** crush hand-crafted feature engineering.

---

## 💡 Key Ideas & Core Contributions
* **ReLU Nonlinearities:** Replaced saturating $\tanh$/sigmoid units with $\max(0, x)$, yielding a ~6x speedup in training convergence and drastically mitigating vanishing gradients.
* **Multi-GPU Parallelism:** Split the network across two 3GB GPUs using custom CUDA kernels and grouped convolutions—early proof that engineering around hardware memory limits unlocks breakthroughs.
* **Regularization & Data Augmentation:**
  * **Dropout** ($p = 0.5$) in fully connected layers to prevent co-adaptation and cut overfitting.
  * Random crops, horizontal flips, and PCA color jittering to multiply effective dataset size.
* **Depth Matters:** Ablation studies showed that removing *any* single convolutional layer degraded top-1 accuracy by ~2%, proving representation depth was essential.

---

## 🔗 Why It Matters for Modern LLMs & GenAI
AlexNet established the **Bitter Lesson** template that still drives GenAI today: combine general-purpose differentiable architectures, massive labeled/unlabeled datasets, and scaled GPU compute. Every major scaling jump since—from ResNet to GPT-3 to frontier multimodal models—follows this exact blueprint.

---

## ⛓️ Connections & Further Reading
* **Architectural Successors:** [Deep Residual Learning (ResNet)](./03_ResNet-2015.md), [CS231n Course Notes](./01_CS231n-CNNs-for-Visual-Recognition.md)
* **Scaling Philosophy:** [GPipe](../06-scaling-systems-and-llms/01_GPipe-2018.md), [Scaling Laws for Neural Language Models](../06-scaling-systems-and-llms/02_Scaling-Laws-for-Neural-Language-Models-2020.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * Which design choices in AlexNet survived (ReLU, Dropout, GPU parallelism, augmentation) vs. became obsolete (Local Response Normalization, huge $11 \times 11$ kernels, giant FC heads)?
* **Personal Insights:**
  * _(Add your notes here after reading)_
