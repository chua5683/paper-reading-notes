---
tags: ["reading-list", "recsys", "search", "ranking", "information-retrieval", "industry-blogs"]
---

# Recommendation Systems & Search Ranking — Seminal & Recent Reading List

A curated roadmap bridging classic industrial foundations with **2022–2025 frontier breakthroughs** in generative recommendation, RecSys scaling laws, neural/hybrid retrieval, LLM test-time compute reranking, and production engineering blogs.

---

## 🚦 Suggested Reading Pathway

1. **Classic Production Funnels & LTR:** Start with `YouTube DNN`, `Wide & Deep / DCN V2`, `LambdaMART`, and Eugene Yan's `System Design for Discovery`.
2. **User Sequence Modeling & Real-Time RecSys:** Read `DIN`, `SASRec`, `ByteDance Monolith`, and `Pinterest TransAct`.
3. **Modern Neural Search Retrieval:** Study `DPR`, `SPLADE v2`, and `ColBERTv2` to master the hybrid dense + sparse + multi-vector retrieval stack.
4. **The 2023–2025 Generative & Scaling Wave:** Dive into `DSI`, `TIGER`, `Meta HSTU`, `Meta Wukong`, `Kuaishou OneRec`, `RankGPT / RankZephyr`, and `Rank1`.
5. **Production Reality Checks (Industry Blogs):** Study how `Netflix`, `Meta Andromeda`, `LinkedIn LiGNN`, `Airbnb`, and `DoorDash` actually ship these ideas under strict millisecond budgets.

---

## ✅ Recommendation Systems Checklist (12 Items)

### Seminal Foundations
* [ ] Covington et al. (2016) — *[Deep Neural Networks for YouTube Recommendations](../topics/08-recommendation-systems/01_YouTube-DNN-2016.md)* ([Google Research](https://research.google/pubs/deep-neural-networks-for-youtube-recommendations/))
* [ ] Cheng et al. (2016) & Wang et al. (2021) — *[Wide & Deep Learning for Recommender Systems (+ DCN V2)](../topics/08-recommendation-systems/02_Wide-and-Deep-2016.md)* ([arXiv:1606.07792](https://arxiv.org/abs/1606.07792))
* [ ] Zhou et al. / Alibaba (2018) — *[Deep Interest Network for Click-Through Rate Prediction (DIN)](../topics/08-recommendation-systems/03_DIN-Deep-Interest-Network-2018.md)* ([arXiv:1706.06978](https://arxiv.org/abs/1706.06978))
* [ ] Kang & McAuley (2018) — *[Self-Attentive Sequential Recommendation (SASRec)](../topics/08-recommendation-systems/04_SASRec-2018.md)* ([arXiv:1808.09781](https://arxiv.org/abs/1808.09781))

### Recent Frontier & Production Systems (2022–2025)
* [ ] Liu et al. / ByteDance (2022) — *[Monolith: Real Time Recommendation System With Collisionless Embedding Table](../topics/08-recommendation-systems/05_Monolith-ByteDance-2022.md)* ([arXiv:2209.07663](https://arxiv.org/abs/2209.07663))
* [ ] Rajput et al. / Google (2023) — *[Recommender Systems with Generative Retrieval (TIGER)](../topics/08-recommendation-systems/07_TIGER-Generative-Retrieval-2023.md)* ([arXiv:2305.05065](https://arxiv.org/abs/2305.05065))
* [ ] Xia et al. / Pinterest (2023) — *[TransAct: Transformer-based Realtime User Action Model](../topics/08-recommendation-systems/06_TransAct-Pinterest-2023.md)* ([arXiv:2306.00248](https://arxiv.org/abs/2306.00248))
* [ ] Zhai et al. / Meta AI (2024) — *[Actions Speak Louder than Words: Trillion-Parameter Sequential Transducers (HSTU)](../topics/08-recommendation-systems/08_Meta-HSTU-Generative-Recommenders-2024.md)* ([arXiv:2402.17152](https://arxiv.org/abs/2402.17152))
* [ ] Zhang et al. / Meta AI (2024) — *[Wukong: Towards a Scaling Law for Large-Scale Recommendation](../topics/08-recommendation-systems/09_Meta-Wukong-Scaling-Law-2024.md)* ([arXiv:2403.02545](https://arxiv.org/abs/2403.02545))
* [ ] Deng, Zhou et al. / Kuaishou (2025) — *[OneRec: Unifying Retrieve and Rank with Generative Recommender and Iterative Preference Alignment](../topics/08-recommendation-systems/10_Kuaishou-OneRec-2025.md)* ([arXiv:2502.18965](https://arxiv.org/abs/2502.18965))
* [ ] Netflix, Meta, LinkedIn & Eugene Yan (2024–2025) — *[Notable Industry Engineering Blogs in RecSys (Netflix Foundation Model, Meta Andromeda, LinkedIn LiGNN, System Design for Discovery)](../topics/08-recommendation-systems/11_Industry-Blogs-RecSys-2024-2025.md)*
* [ ] Kuaishou, Pinterest & 2026 RecSys Wave (2026) — *[2026 Frontier: OneRec-V2 (8B Lazy Decoder), PinRec, GainReason & Conversational RecSys](../topics/08-recommendation-systems/12_2026-Frontier-OneRecV2-PinRec-Reasoning-and-Conversational-RecSys-2026.md)* ([arXiv:2605.21987](https://arxiv.org/abs/2605.21987) / [arXiv:2611.25606](https://arxiv.org/abs/2611.25606))

---

## ✅ Search & Ranking Checklist (9 Items)

### Seminal Foundations & Neural Retrieval
* [ ] Burges / Microsoft Research (2010) — *[From RankNet to LambdaRank to LambdaMART: An Overview](../topics/09-search-and-ranking/01_Learning-to-Rank-LambdaMART-2010.md)* ([MSR-TR-2010-82](https://www.microsoft.com/en-us/research/publication/from-ranknet-to-lambdarank-to-lambdamart-an-overview/))
* [ ] Karpukhin et al. / Meta AI (2020) — *[Dense Passage Retrieval for Open-Domain Question Answering (DPR)](../topics/09-search-and-ranking/02_DPR-Dense-Passage-Retrieval-2020.md)* ([arXiv:2004.04906](https://arxiv.org/abs/2004.04906))
* [ ] Formal et al. / Naver Labs (2021) — *[SPLADE v2: Sparse Lexical and Expansion Model for Information Retrieval](../topics/09-search-and-ranking/03_SPLADE-v2-Sparse-Neural-Retrieval-2021.md)* ([arXiv:2109.10086](https://arxiv.org/abs/2109.10086))
* [ ] Santhanam, Khattab et al. / Stanford (2022) — *[ColBERTv2: Effective and Efficient Retrieval via Lightweight Late Interaction](../topics/09-search-and-ranking/04_ColBERTv2-Late-Interaction-2022.md)* ([arXiv:2112.01488](https://arxiv.org/abs/2112.01488))
* [ ] Tay, Metzler et al. / Google (2022) — *[Transformer Memory as a Differentiable Search Index (DSI)](../topics/09-search-and-ranking/05_DSI-Differentiable-Search-Index-2022.md)* ([arXiv:2202.06991](https://arxiv.org/abs/2202.06991))

### Recent Frontier: LLM Reranking, Test-Time Compute & Industry Search (2023–2025)
* [ ] Sun et al. & Pradeep et al. (2023) — *[LLM Listwise Reranking: RankGPT & RankZephyr](../topics/09-search-and-ranking/06_RankGPT-and-RankZephyr-LLM-Reranking-2023.md)* ([arXiv:2304.09542](https://arxiv.org/abs/2304.09542) / [arXiv:2312.02724](https://arxiv.org/abs/2312.02724))
* [ ] Weller et al. / Johns Hopkins (2025) — *[Rank1: Test-Time Compute for Reranking in Information Retrieval](../topics/09-search-and-ranking/07_Rank1-Test-Time-Compute-Reranking-2025.md)* ([arXiv:2502.18418](https://arxiv.org/abs/2502.18418))
* [ ] Airbnb, Google & DoorDash (2019–2025) — *[Industry Search Ranking Case Studies & Engineering Blogs (Airbnb Search, Google DCN V2, DoorDash Search)](../topics/09-search-and-ranking/08_Industry-Search-Ranking-Airbnb-DoorDash-Blogs.md)*
* [ ] Microsoft Research, Ai et al. (2026) — *[2026 Frontier: Agentic-R, AgentIR Reasoning Retrieval, Deep Research IR & Production ColPali](../topics/09-search-and-ranking/09_2026-Frontier-Agentic-Search-Deep-Research-IR-and-ColPali-Scale-2026.md)* ([arXiv:2601.11888](https://arxiv.org/abs/2601.11888) / [arXiv:2603.04384](https://arxiv.org/abs/2603.04384) / [arXiv:2611.17726](https://arxiv.org/abs/2611.17726))

---

[← Back to Repository Home](../README.md)
