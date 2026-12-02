---
title: "Language Models are Few-Shot Learners"
authors: ["Tom B. Brown", "Benjamin Mann", "Nick Ryder", "Melanie Subbiah", "Jared Kaplan", "Prafulla Dhariwal", "Arvind Neelakantan", "Pranav Shyam", "Girish Sastry", "Amanda Askell", "Ilya Sutskever", "Dario Amodei", "et al."]
year: 2020
venue: "NeurIPS 2020"
url: "https://arxiv.org/abs/2005.14165"
topic: "06-scaling-systems-and-llms"
reading_list: ["ilya-sutskever-30"]
status: "to-read"
tags: ["gpt-3", "in-context-learning", "few-shot", "llm", "emergence", "autoregressive"]
---

# Language Models are Few-Shot Learners (GPT-3)

> **Paper:** [arXiv:2005.14165](https://arxiv.org/abs/2005.14165) | **Authors:** Tom B. Brown, Jared Kaplan, Ilya Sutskever, Dario Amodei et al. (OpenAI, 2020) | **Reading List:** Ilya's Top 30 (#29, Companion Classic)

## 📌 Executive Summary
The paper that proved [Scaling Laws](./02_Scaling-Laws-for-Neural-Language-Models-2020.md) unlock qualitatively new capabilities. Scaling an autoregressive decoder-only Transformer by 100x from GPT-2 (1.5B) to **GPT-3 (175B parameters)** trained on 300B tokens revealed **In-Context Learning (ICL)**: without a single gradient update or task-specific fine-tuning, GPT-3 could perform translation, arithmetic, coding, QA, and reasoning simply from natural-language instructions and a handful of prompt examples.

---

## 💡 Key Ideas & Core Contributions
* **In-Context Learning (Zero-Shot, One-Shot, Few-Shot):** Replaces the pretrain-then-finetune paradigm with prompting—the forward pass itself acts as a meta-learner adapting rapidly to tasks described inside the context window!
* **Emergent Capability Curves with Scale:** Evaluates 8 model sizes (125M to 175B parameters) across dozens of NLP benchmarks, showing that the gap between zero-shot and few-shot performance *widens dramatically* as model size grows—larger models are dramatically better meta-learners.
* **Data Curation & Quality Filtering:** Combines filtered Common Crawl (scored against high-quality WebText via a classifier), WebText2, Books, and Wikipedia, plus explicit **data contamination analysis** to separate genuine generalization from benchmark memorization.
* **Honest Limitations Identified Early:** Documents weaknesses in multi-step comparison/common-sense physics, repetition in long generation, bidirectional fill-in-the-blank tasks, and societal biases—directly motivating instruction tuning (InstructGPT / RLHF) and reasoning models.

---

## 🔗 Why It Matters for Modern LLMs & GenAI
GPT-3 sparked the modern Generative AI era. It demonstrated that **a single general-purpose autoregressive foundation model** trained purely on next-token prediction can absorb enough world knowledge and meta-learning capability to act as a universal text interface.

---

## ⛓️ Connections & Further Reading
* **Empirical Precursor:** [Scaling Laws for Neural Language Models](./02_Scaling-Laws-for-Neural-Language-Models-2020.md)
* **Compute-Optimal Follow-Up:** [Chinchilla: Training Compute-Optimal LLMs](./04_Chinchilla-Compute-Optimal-LLMs-2022.md)
* **Architectural Lineage:** [Attention Is All You Need](../03-attention-and-transformers/02_Attention-Is-All-You-Need-2017.md), [The Unreasonable Effectiveness of RNNs](../02-sequence-modeling-and-rnns/01_Unreasonable-Effectiveness-of-RNNs-2015.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * How does in-context learning work mechanistically (e.g., implicit gradient descent / induction heads inside Transformer forward passes)?
* **Personal Insights:**
  * _(Add your notes here after reading)_
