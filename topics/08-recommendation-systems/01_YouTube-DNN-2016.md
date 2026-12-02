---
title: "Deep Neural Networks for YouTube Recommendations"
authors: ["Paul Covington", "Jay Adams", "Emre Sargin"]
year: 2016
venue: "RecSys 2016"
url: "https://research.google/pubs/deep-neural-networks-for-youtube-recommendations/"
topic: "08-recommendation-systems"
reading_list: ["recsys-and-search-ranking"]
status: "to-read"
tags: ["recsys", "youtube", "two-stage-funnel", "candidate-generation", "ranking", "industry"]
---

# Deep Neural Networks for YouTube Recommendations

> **Paper:** [Google Research (RecSys 2016)](https://research.google/pubs/deep-neural-networks-for-youtube-recommendations/) | **Authors:** Paul Covington, Jay Adams, Emre Sargin (Google, 2016)

## 📌 Executive Summary
The architectural blueprint for almost every modern web-scale recommendation system. Facing billions of users, millions of videos, extreme freshness requirements, and noisy implicit feedback, YouTube formalized the **two-stage funnel**: a fast **Candidate Generation** neural network that narrows millions of videos down to hundreds via approximate nearest neighbor (ANN) search, followed by a rich **Ranking** neural network that scores candidates using hundreds of dense and sparse features optimized for **expected watch time**.

---

## 💡 Key Ideas & Core Contributions
* **Two-Stage Architecture (Retrieval → Ranking):**
  1. **Candidate Generation (Extreme Multi-Class Classification):** Predicts the next video watched as softmax classification over millions of video IDs using sampled softmax, averaging watch/search history embeddings plus demographics and **example age** (crucial for capturing viral freshness!). At serving time, reduces to fast dot-product ANN search.
  2. **Ranking (Weighted Logistic Regression):** Scores a few hundred candidates with rich cross-features (user's past interactions with that channel, impressions-without-clicks, video metadata).
* **Optimizing Expected Watch Time (Not Clicks):** Weights positive training examples by watch duration $T_i$ (negatives get weight $1$), so learned odds $e^{Wx+b} \approx \mathbb{E}[T]$ directly predict expected watch time—defeating clickbait!
* **Avoiding Future Leakage ("Holdout" & Asymmetric Co-Watch):** Predicts the *next* watch rather than randomly held-out watches so the model learns asymmetric temporal progression (e.g., viral video $\to$ related follow-up) rather than leaking future information.
* **Continuous Feature Normalization:** Feeds continuous features alongside their quantiles/powers ($x, x^2, \sqrt{x}$) so ReLU MLPs can represent nonlinear feature relationships easily.

---

## 🔗 Why It Matters Today
Nearly every industrial feed (Meta, TikTok, Pinterest, LinkedIn, Netflix) adopted YouTube's multi-stage funnel (Retrieval $\to$ Pre-Ranking $\to$ Ranking $\to$ Re-Ranking). Today's frontier **generative recommenders** ([TIGER](./07_TIGER-Generative-Retrieval-2023.md), [Meta HSTU](./08_Meta-HSTU-Generative-Recommenders-2024.md), [Kuaishou OneRec](./10_Kuaishou-OneRec-2025.md)) are explicitly trying to unify and transcend this classic cascade!

---

## ⛓️ Connections & Further Reading
* **Sibling Google Paper:** [Wide & Deep Learning for Recommender Systems](./02_Wide-and-Deep-2016.md)
* **Modern Unification of Retrieval & Ranking:** [Kuaishou OneRec (2025)](./10_Kuaishou-OneRec-2025.md), [Meta HSTU (2024)](./08_Meta-HSTU-Generative-Recommenders-2024.md)
* **Industry System Design Guide:** [Industry Blogs: RecSys (2024–2025)](./11_Industry-Blogs-RecSys-2024-2025.md)

---

## 📝 My Reading Notes & Takeaways
* _Status: To Read_
* **Key Questions:**
  * Why is the `example_age` feature set to zero (or negative) at serving time, and how does it eliminate historical popularity bias?
* **Personal Insights:**
  * _(Add your notes here after reading)_
