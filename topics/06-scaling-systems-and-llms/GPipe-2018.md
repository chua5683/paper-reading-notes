---
title: "GPipe: Efficient Training of Giant Neural Networks using Pipeline Parallelism"
authors: ["Yanping Huang", "Youlong Cheng", "Ankur Bapna", "Orhan Firat", "Mia Xu Chen", "Dehao Chen", "HyoukJoong Lee", "Jiquan Ngiam", "Quoc V. Le", "Yonghui Wu", "Zhifeng Chen"]
year: 2018
venue: "NeurIPS 2019"
url: "https://arxiv.org/abs/1811.06965"
topic: "06-scaling-systems-and-llms"
reading_list: ["ilya-sutskever-30"]
status: "to-read"
tags: ["gpipe", "pipeline-parallelism", "distributed-training", "systems", "scaling", "activation-checkpointing"]
---

# GPipe: Efficient Training of Giant Neural Networks using Pipeline Parallelism

> **Paper:** [arXiv:1811.06965](https://arxiv.org/abs/1811.06965) | **Authors:** Yanping Huang et al. (Google Brain, 2018) | **Reading List:** Ilya's Top 30 (#10)

## 📌 Executive Summary
As neural networks grew larger than a single accelerator's HBM memory, naive layer-by-layer model parallelism left most GPUs/TPUs idle waiting for activations and gradients. **GPipe** solved this with **micro-batch pipeline parallelism** combined with **activation recomputation (checkpointing)**—achieving near-linear scaling across accelerators while preserving exact synchronous SGD semantics, and enabling a 557M-parameter AmoebaNet and a 6B-parameter multilingual Transformer!

---

## 💡 Key Ideas & Core Contributions
* **Micro-Batch Pipeline Parallelism:** Partition a sequential $L$-layer model across $K$ accelerators, then split each mini-batch of size $N$ into $M$ smaller **micro-batches** streamed concurrently through the $K$ pipeline stages.
* **Minimizing the Pipeline Bubble:** Synchronous gradient accumulation across $M$ micro-batches shrinks the idle bubble fraction to $O\left(\frac{K - 1}{M + K - 1}\right)$—becoming negligible whenever $M \ge 4K$!
* **Activation Recomputation (Rematerialization):** Stores only activations at partition boundaries during the forward pass and recomputes intermediate layer activations on the fly during backprop, dropping peak activation memory from $O(N \cdot L)$ to $O\left(N + \frac{L}{K} \cdot \frac{N}{M}\right)$.
* **Exact Synchronous Optimization:** Unlike asynchronous pipeline schemes (PipeDream), gradients are applied synchronously at mini-batch boundaries, guaranteeing identical convergence regardless of accelerator count $K$.

---

## 🔗 Why It Matters for Modern LLMs & GenAI
Pipeline Parallelism (PP) from GPipe is one of the three pillars of **3D Parallelism** (Data + Tensor + Pipeline Parallelism, alongside FSDP/ZeRO) used to train every frontier LLM today (GPT-4, Llama 3, DeepSeek, Gemini). Its micro-batch scheduling and rematerialization directly inspired 1F1B schedules (Megatron-LM) and Zero-Bubble / DualPipe schedules.

---

## ⛓️ Connections & Further Reading
* **Empirical Law of Scaling:** [Scaling Laws for Neural Language Models](./Scaling-Laws-for-Neural-Language-Models-2020.md), [Chinchilla](./Chinchilla-Compute-Optimal-LLMs-2022.md)
* **Early Multi-GPU Roots:** [AlexNet](../04-computer-vision-and-cnns/AlexNet-2012.md), [Seq2Seq](../02-sequence-modeling-and-rnns/Seq2Seq-Learning-2014.md), [Deep Speech 2](../08-speech-and-multimodal/Deep-Speech-2-2015.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * How does Megatron-LM's 1F1B (one-forward-one-backward) schedule improve peak activation memory over GPipe's all-forward-then-all-backward schedule?
* **Personal Insights:**
  * _(Add your notes here after reading)_
