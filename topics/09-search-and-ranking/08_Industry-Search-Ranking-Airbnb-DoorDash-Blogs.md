---
title: "Industry Search Ranking Case Studies & Engineering Blogs (Airbnb, DoorDash, Google)"
authors: ["Malay Haldar et al. (Airbnb)", "Ruoxi Wang et al. (Google)", "DoorDash Engineering"]
year: 2025
venue: "KDD / WWW / Industry Engineering Blogs"
url: "https://arxiv.org/abs/1810.09591"
topic: "09-search-and-ranking"
reading_list: ["recsys-and-search-ranking"]
status: "to-read"
tags: ["search", "ranking", "industry-blogs", "airbnb", "doordash", "google", "position-bias", "marketplace"]
---

# Industry Search Ranking Case Studies & Engineering Blogs (Airbnb, DoorDash, Google)

Academic IR benchmarks (MS MARCO, BEIR) focus on text-only relevance, whereas **production marketplace and e-commerce search** must jointly optimize query intent, two-sided marketplace conversion, price/distance/availability, position bias, cold-start listings, and sub-50ms latency. These papers and engineering blogs are essential reading for real-world search ranking.

---

## 1. Airbnb: *Applying & Improving Deep Learning for Airbnb Search* (KDD 2019 & 2020)
* **Papers:** *Applying Deep Learning to Airbnb Search* ([arXiv:1810.09591](https://arxiv.org/abs/1810.09591)) & *Improving Deep Learning for Airbnb Search* ([arXiv:2002.05515](https://arxiv.org/abs/2002.05515)) — Malay Haldar et al.
* **Why It's Legendary:** The most brutally honest industrial engineering chronicle of migrating a mature **GBDT ([LambdaMART](./01_Learning-to-Rank-LambdaMART-2010.md))** search ranker to **Deep Neural Networks**:
  * **Early Failures & Feature Hygiene:** Simply throwing raw GBDT features into a DNN *lost* badly! Success required smooth bell-curve feature normalization (log/power transforms), preventing outlier explosions, and carefully handling missing values.
  * **Two-Tower + Pairwise Ranking:** Learned smooth listing/query embeddings and pairwise ranking losses directly predicting **bookings** (not just clicks!), while penalizing host rejections.
  * **Position Bias & Cold Start:** Introduced explicit **position-bias dropout** during training (zeroing out the position feature at inference) and dedicated cold-start estimation for brand-new listings with zero booking history.
  * **Journey Architecture:** Later follow-ups modeled entire multi-day guest **search journeys** using sequence models!

---

## 2. Google: *DCN V2 — Practical Lessons for Web-Scale Learning to Rank Systems* (WWW 2021)
* **Paper:** [arXiv:2008.13535](https://arxiv.org/abs/2008.13535) — Ruoxi Wang, Ed H. Chi et al. (Google)
* **Why Read It:** Packed with production ranking ablations across Google's web-scale LTR systems—showing why low-rank Mixture-of-Experts **Cross Layers** (`DCN-V2`) beat standard MLPs and heavy Transformer blocks on strict-latency tabular/contextual search features, plus practical guidance on initialization, optimizers, and stacked vs. parallel cross-network topologies.

---

## 3. DoorDash Engineering Blog (2024–2025): *Global Search Engine, Transformer Ranking & Conversational Commerce*
* **Source:** [DoorDash Engineering Blog](https://careersatdoordash.com/engineering-blog/) (2024–2025)
* **Key Industrial Milestones:**
  * **In-House Global Search Engine (2024):** Migrating off third-party search engines to custom-built low-latency indexing and query understanding spanning restaurants, grocery, and retail SKUs (where real-time inventory, store hours, and delivery radius change every minute!).
  * **Transformer Sequence Ranking & Position Bias Debiasing (2024–2025):** Deploying deep Transformer models over real-time consumer session histories for homepage & search ranking while addressing marketplace A/B testing interference and position bias.
  * **Agentic / Conversational Search (*Ask DoorDash*):** Combining structured search ranking with LLM intent extraction for natural-language multi-constraint food & retail discovery.

---

## ⛓️ Connections & Further Reading
* **LTR Foundation:** [From RankNet to LambdaRank to LambdaMART](./01_Learning-to-Rank-LambdaMART-2010.md)
* **Modern Neural & LLM Retrieval/Reranking:** [SPLADE v2](./03_SPLADE-v2-Sparse-Neural-Retrieval-2021.md), [ColBERTv2](./04_ColBERTv2-Late-Interaction-2022.md), [Rank1 (2025)](./07_Rank1-Test-Time-Compute-Reranking-2025.md)
* **RecSys Industry Blogs Companion:** [Industry Blogs: RecSys (2024–2025)](../08-recommendation-systems/11_Industry-Blogs-RecSys-2024-2025.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Personal Insights:**
  * _(Add your notes here as you read each case study)_
