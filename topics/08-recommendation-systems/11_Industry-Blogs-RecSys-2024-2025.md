---
title: "Notable Industry Engineering Blogs & Production Case Studies in RecSys (2024–2025)"
authors: ["Netflix TechBlog", "Meta Engineering", "LinkedIn Engineering", "Eugene Yan"]
year: 2025
venue: "Industry Engineering Blogs & KDD/arXiv"
url: "https://netflixtechblog.com/"
topic: "08-recommendation-systems"
reading_list: ["recsys-and-search-ranking"]
status: "to-read"
tags: ["recsys", "industry-blogs", "netflix", "meta-andromeda", "linkedin-lignn", "system-design"]
---

# Notable Industry Engineering Blogs & Production Case Studies in RecSys (2024–2025)

A curated digest of must-read **production engineering blogs and applied industry systems** that document how top tech companies are actually deploying foundation models, hardware-co-designed retrieval, and web-scale GNNs in production.

---

## 1. Netflix TechBlog (2025): *Foundation Model for Personalized Recommendation*
* **Source:** [Netflix TechBlog](https://netflixtechblog.com/) (March 2025 + follow-up serving posts in late 2025/2026)
* **The Shift:** Moving away from dozens of isolated, surface-specific models ("Continue Watching", "Top Picks", "Because You Watched") to a **centralized Member Foundation Model** trained across hundreds of billions of interactions from 300M+ members.
* **Key Engineering Ideas:**
  * **BPE-Inspired Interaction Tokenization:** Compresses long, repetitive user watch histories into compact semantic event tokens preserving engagement type and watch duration.
  * **Three Serving Paradigms Evaluated:** Serving a giant foundation model within strict millisecond budgets via (1) **centralized embedding stores**, (2) **distilled/sliced subgraphs**, and (3) **downstream task fine-tuning**.
* **Takeaway:** Shows the practical organizational and infrastructure path for migrating a mature multi-surface RecSys stack onto a shared foundation model.

---

## 2. Meta Engineering (2024–2025): *Andromeda — Next-Generation Personalized Ads Retrieval Engine*
* **Source:** [Engineering at Meta](https://engineering.fb.com/) (2024–2025)
* **The Shift:** Solving the **retrieval bottleneck** as generative AI ad tools (Advantage+) exploded ad-creative volume by orders of magnitude—requiring Meta to narrow tens of millions of ads down to thousands in milliseconds without sacrificing ranking-grade personalization.
* **Key Engineering Ideas:**
  * **Hardware–Software Co-Design:** Deeply co-designed neural retrieval architectures alongside **NVIDIA Grace Hopper Superchips** and **Meta's custom MTIA** accelerators, fusing model & retrieval kernels to scale retrieval model complexity exponentially (~10,000x capacity leap) while serving billions of evaluations/sec.
  * **Creative-First Matching:** Moves away from brittle manual audience targeting toward deep semantic matching between ad creative content and user behavior streams.

---

## 3. LinkedIn (2024): *LiGNN — Graph Neural Networks at LinkedIn*
* **Paper:** [arXiv:2402.11139](https://arxiv.org/abs/2402.11139) (Fedor Borisyuk et al., LinkedIn, KDD 2024)
* **The Shift:** Deploying a unified web-scale **Graph Neural Network** across Jobs, Feed, People You May Know (PYMK), and Ads on LinkedIn's heterogeneous professional graph.
* **Key Engineering Ideas:**
  * **Temporal Graph Architectures & Cold-Start Graph Densification:** Prevents future temporal leakage and solves sparse cold-start items by densifying graph edges via semantic/attribute similarity.
  * **7x Distributed Training Speedup:** Adaptive neighbor sampling, local gradient optimization, and grouped mini-batch sharing drastically cut cross-machine communication overhead.

---

## 4. Eugene Yan: *System Design for Recommendations and Search*
* **Blog:** [eugeneyan.com/writing/system-design-for-discovery](https://eugeneyan.com/writing/system-design-for-discovery/)
* **Why Read It:** The single clearest practitioner blueprint for industrial discovery systems, cleanly organizing real-world designs from **Alibaba, DoorDash, Etsy, Facebook, Instagram, LinkedIn, Netflix, Pinterest, and YouTube** across two axes:
  1. **Offline vs. Online** (batch training, feature stores, ANN index builds vs. low-latency inference, real-time feature lookup).
  2. **Retrieval vs. Ranking** (two-tower/graph/lexical recall vs. heavy multi-task scoring + business re-ranking).

---

## ⛓️ Connections & Further Reading
* **Companion Papers in Topic 09:** [Meta HSTU (2024)](./08_Meta-HSTU-Generative-Recommenders-2024.md), [Meta Wukong (2024)](./09_Meta-Wukong-Scaling-Law-2024.md), [Pinterest TransAct (2023)](./06_TransAct-Pinterest-2023.md), [Kuaishou OneRec (2025)](./10_Kuaishou-OneRec-2025.md)
* **Search Engineering Companion:** [Industry Search Ranking Case Studies (Airbnb, DoorDash, Google)](../09-search-and-ranking/08_Industry-Search-Ranking-Airbnb-DoorDash-Blogs.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Personal Insights:**
  * _(Add your notes here as you read each blog post)_
