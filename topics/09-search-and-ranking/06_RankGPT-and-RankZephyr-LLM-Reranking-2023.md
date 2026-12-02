---
title: "LLM Listwise Reranking: RankGPT & RankZephyr"
authors: ["Weiwei Sun", "Lingyong Yan", "Xinyu Ma", "Shuaiqiang Wang", "Pengjie Ren", "Zhumin Chen", "Dawei Yin", "Zhaochun Ren", "Ronak Pradeep", "Sahel Sharifymoghaddam", "Jimmy Lin"]
year: 2023
venue: "EMNLP 2023 & arXiv (2023)"
url: "https://arxiv.org/abs/2304.09542"
topic: "09-search-and-ranking"
reading_list: ["recsys-and-search-ranking"]
status: "to-read"
tags: ["search", "reranking", "llm-reranker", "listwise", "rankgpt", "rankzephyr", "distillation"]
---

# LLM Listwise Reranking: RankGPT & RankZephyr

> **Papers:** *Is ChatGPT Good at Search? (RankGPT)* ([arXiv:2304.09542](https://arxiv.org/abs/2304.09542), Sun et al., EMNLP 2023) & *RankZephyr* ([arXiv:2312.02724](https://arxiv.org/abs/2312.02724), Pradeep, Sharifymoghaddam & Jimmy Lin, 2023)

## 📌 Executive Summary
Traditional neural rerankers (MonoBERT / MonoT5 cross-encoders) score each `(query, document)` pair **independently (pointwise)**—blind to how candidates compare against one another. **RankGPT** showed that prompting an LLM to output a **listwise permutation** (`[3] > [1] > [5] > ...`) over a sliding window of candidate passages beats supervised neural rerankers zero-shot across TREC and BEIR! **RankZephyr** then proved you don't need expensive closed APIs: distilling GPT-3.5/GPT-4 permutations into a **7B open-weights LLM** matches or beats GPT-4 on zero-shot listwise reranking!

---

## 💡 Key Ideas & Core Contributions
* **Instructional Permutation Generation (RankGPT):** Feeds the query and $M$ numbered passages `[1]..[M]` into the LLM and asks it to directly output the ranked passage IDs `[3] > [1] > [2]`. Seeing multiple candidates simultaneously allows **direct cross-document comparison** (catching redundancy, nuance, and relative completeness).
* **Sliding Window Strategy:** Because context windows and attention degrade over 100+ passages, RankGPT applies a bottom-to-top **sliding window** (e.g., window size $w=20$, stride $s=10$) that bubbles the top-relevance documents to the very top of the ranking—just like one pass of bubble sort!
* **Permutation Distillation into Fast Open Models (RankZephyr):**
  * **Two-Stage Distillation:** Trains Zephyr-7B first on GPT-3.5 permutations (100k queries), then refines on high-quality GPT-4 permutations (5k queries).
  * **Input Order Shuffling & Variable Window Lengths:** Randomizes initial passage order during training to cure **position bias** (where vanilla LLMs favor passages near the start/end of the prompt) and improves robustness across varied candidate counts.

---

## 🔗 Why It Matters Today
Listwise LLM reranking transformed **high-precision search, RAG, and agentic retrieval**—and set the exact stage for the 2025 breakthrough of **reasoning / test-time compute rerankers** like [Rank1 (2025)](./07_Rank1-Test-Time-Compute-Reranking-2025.md) and **REARANK**.

---

## ⛓️ Connections & Further Reading
* **Next Evolution (Test-Time Compute Reranking):** [Rank1 (2025)](./07_Rank1-Test-Time-Compute-Reranking-2025.md)
* **First-Stage Retrievers Feeding Rerankers:** [DPR](./02_DPR-Dense-Passage-Retrieval-2020.md), [SPLADE v2](./03_SPLADE-v2-Sparse-Neural-Retrieval-2021.md), [ColBERTv2](./04_ColBERTv2-Late-Interaction-2022.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * How can you make listwise LLM reranking fast enough for latency-sensitive production search (e.g., first-token logit extraction / First-token Listwise Reranking vs. full permutation decoding)?
* **Personal Insights:**
  * _(Add your notes here after reading)_
