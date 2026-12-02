---
tags: ["evolution", "roadmap", "recsys", "collaborative-filtering", "two-tower", "din", "dcn", "generative-recommendation"]
---

# Evolution of Recommendation Systems (RecSys)

How recommendation systems evolved from hand-crafted content similarity and matrix factorization to deep two-stage funnels, target-attention sequence rankers, real-time streaming engines, and today's trillion-parameter generative foundation models.

```mermaid
flowchart TD
    A["1. Rules & Content-Based Filtering<br/>(TF-IDF, Metadata, Heuristics)"] --> B["2. Collaborative Filtering & Matrix Factorization<br/>(Item-CF, SVD, ALS, BPR 2003–10)"]
    B --> C["3. Feature-Interaction Shallow ML<br/>(LR + GBDT, Factorization Machines 2010–15)"]
    C --> D["4. Deep Learning Multi-Stage Funnel<br/>(YouTube Two-Tower, Wide & Deep, DeepFM, DCN V2, MMoE 2016–21)"]
    D --> E["5. User Sequence, Graph & Real-Time Systems<br/>(DIN, SASRec, Monolith, PinnerFormer, TransAct, LiGNN 2018–24)"]
    E --> F["6. Scaling Laws & Generative Recommendation<br/>(TIGER Semantic IDs, Meta HSTU & Wukong, Kuaishou OneRec, Netflix FM, Andromeda 2023–26)"]
```

---

## Era 1 — Rules, Popularity & Content-Based Filtering (1990s–Early 2000s)
* **Core Idea:** Represent items via explicit attributes (genres, tags, TF-IDF keywords) and recommend items whose metadata matches what the user previously consumed.
* **What It Solved:** Simple, interpretable, and handles brand-new items (zero cold-start item issue) without needing crowd interaction logs.
* **Limitation:** **Over-specialization ("filter bubble")**—cannot discover surprising cross-genre tastes or subtle quality differences not captured by shallow metadata tags.

## Era 2 — Collaborative Filtering & Matrix Factorization (2003–2010)
* **Core Idea:** *"Users who behaved similarly in the past will like similar items in the future."*
  * **Neighborhood CF (Amazon Item-to-Item CF):** Co-occurrence / cosine similarity between items across user histories.
  * **Latent Factor Models (Netflix Prize — SVD, ALS, BPR):** Factorize the sparse user–item interaction matrix $R \approx U V^T$ into dense low-dimensional user and item embeddings!
* **What It Solved:** Unlocked genuine serendipitous discovery purely from behavioral wisdom of the crowd, without manual item tagging.
* **Limitation:** Linear inner products cannot easily incorporate rich **contextual signals** (time of day, device, location, user demographics, multi-modal thumbnails) and struggle badly with **cold-start users/items**.

## Era 3 — Feature-Interaction Tabular ML: LR, GBDT & Factorization Machines (2010–2015)
* **Core Idea:** Recast recommendation ranking as supervised **CTR / conversion prediction** using rich user, item, and context features:
  * **Logistic Regression (FTRL) + Manual Cross-Features:** Massive sparse linear models trained online at ad scale.
  * **GBDT + LR (Facebook 2014):** Use boosted trees to automatically discover nonlinear feature splits fed into a linear model.
  * **Factorization Machines (FM / FFM):** Learn pairwise feature interactions $\langle \mathbf{v}_i, \mathbf{v}_j \rangle x_i x_j$ even for rare feature pairs that never co-occurred!
* **What It Solved:** Seamlessly combined collaborative IDs, metadata, and real-time context into a single supervised CTR objective.
* **Limitation:** Still capped at shallow 2nd-order interactions (FM) or brittle manual feature crosses, unable to digest raw multimodal content or long chronological behavior sequences.

## Era 4 — The Deep Learning Multi-Stage Funnel (2016–2021)
* **Core Idea:** Formalized the industrial **Multi-Stage Cascade** (`Retrieval → Pre-Ranking → Ranking → Re-Ranking`) powered by specialized neural architectures:
  * **Candidate Retrieval (Two-Tower / Dual-Encoder):** Separate user tower and item tower trained with sampled softmax / InfoNCE so millions of items are retrieved in milliseconds via ANN search (**YouTube DNN**).
  * **Feature-Crossing Ranking:** Combine memorization and generalization (**Wide & Deep**), explicit low-rank polynomial crosses (**DeepFM**, **DCN / DCN V2**), and **DLRM**.
  * **Multi-Task Learning (MTL):** Predict clicks, watch-time, likes, shares, and hides simultaneously using shared/specialized experts (**MMoE**, **PLE**) to prevent negative transfer!
* **In This Repo:** [YouTube DNN (2016)](./01_YouTube-DNN-2016.md), [Wide & Deep & DCN V2 (2016/2021)](./02_Wide-and-Deep-2016.md), [Eugene Yan's System Design Guide](./11_Industry-Blogs-RecSys-2024-2025.md).
* **Limitation:** Pooling a user's entire past history into one static vector loses fine-grained interest dynamics; fragmented multi-stage pipelines suffer from **objective mismatch** between retrieval and ranking; scaling up sparse embedding tables hits HBM memory walls without smooth scaling laws.

## Era 5 — Sequential Behavior Modeling, Graphs & Real-Time Streaming (2018–2024)
* **Core Idea:** Treat user behavior as a **living, chronological stream** (and heterogeneous interaction graph) rather than a flat bag of features:
  * **Target Attention:** Dynamically attend over past user behaviors conditioned on the candidate item (**Alibaba DIN**, extended to lifelong sequences in **SIM / TWIN**).
  * **Causal Self-Attention:** Apply Transformers directly to chronological item histories (**SASRec**, **BERT4Rec**, **Pinterest PinnerFormer** & real-time **TransAct / TransAct V2**).
  * **Web-Scale Graph Neural Networks:** Propagate multi-hop collaborative & cold-start signals (**PinSage**, **LinkedIn LiGNN**).
  * **Real-Time Streaming Online Learning:** Eliminate hash collisions and sync live user feedback to serving models within minutes (**ByteDance Monolith**).
* **In This Repo:** [DIN (2018)](./03_DIN-Deep-Interest-Network-2018.md), [SASRec (2018)](./04_SASRec-2018.md), [ByteDance Monolith (2022)](./05_Monolith-ByteDance-2022.md), [Pinterest TransAct (2023)](./06_TransAct-Pinterest-2023.md), [LinkedIn LiGNN (2024)](./11_Industry-Blogs-RecSys-2024-2025.md).
* **Limitation:** Still largely bolted onto legacy DLRMs and multi-stage cascades; adding more GPU FLOPs did not yet yield reliable LLM-style scaling curves.

## Era 6 — RecSys Scaling Laws, Foundation Models & Generative Recommendation (2023–2026)
* **Core Idea:** Unify RecSys with the **LLM scaling & generative paradigm**:
  1. **Semantic IDs & Generative Retrieval:** Quantize multimodal item embeddings into hierarchical discrete tokens (RQ-VAE / Balanced RQ-KMeans) and autoregressively generate recommended items via beam search—eliminating giant atomic ID tables and solving cold start (**Google TIGER**, **Pinterest PinRec**).
  2. **Predictable RecSys Scaling Laws:** Scale sequential transduction up to **1.5 trillion parameters** with pointwise attention (**Meta HSTU**) and dense feature interactions via stacked Factorization Machines (**Meta Wukong**)—proving smooth power-law scaling with compute!
  3. **Collapsing the Entire Cascade End-to-End:** Replace Retrieval + Pre-Ranking + Ranking + Re-Ranking with a single sparse-MoE encoder–decoder trained with **session-wise generation + Reward Model DPO** in live production (**Kuaishou OneRec**)!
  4. **Unified Member Foundation Models & Hardware Co-Design:** Replace siloed surface models with centralized foundation models (**Netflix 2025**) and hardware-co-designed billion-QPS semantic retrieval (**Meta Andromeda**).
* **In This Repo:** [TIGER (2023)](./07_TIGER-Generative-Retrieval-2023.md), [Meta HSTU (2024)](./08_Meta-HSTU-Generative-Recommenders-2024.md), [Meta Wukong (2024)](./09_Meta-Wukong-Scaling-Law-2024.md), [Kuaishou OneRec (2025)](./10_Kuaishou-OneRec-2025.md), [Industry RecSys Blogs (Netflix, Meta Andromeda, LinkedIn)](./11_Industry-Blogs-RecSys-2024-2025.md).
* **Open Frontier (2026+):** Long-horizon RL for multi-session user satisfaction (beyond myopic watch-time), conversational/agentic shopping & discovery, and native multimodal LLM–RecSys convergence.

---

## 📊 Quick Comparison

| Era | Core Paradigm | Representative Models / Systems | Key Breakthrough | Main Bottleneck |
| :--- | :--- | :--- | :--- | :--- |
| **1. Content-Based** | Metadata & keyword similarity | TF-IDF, rules | Cold-start friendly, simple | Filter bubble; misses crowd wisdom |
| **2. Collaborative Filtering** | Matrix factorization & co-occurrence | Item-CF, SVD, ALS, BPR | Latent taste discovery | Linear; poor context & cold-start |
| **3. Feature ML** | Supervised CTR on tabular crosses | LR+FTRL, GBDT+LR, FM | Flexible contextual signals | Shallow crosses; heavy feature engineering |
| **4. Deep Multi-Stage** | Two-Tower retrieval + DNN ranking | YouTube DNN, Wide & Deep, DCN V2, MMoE | Web-scale nonlinear ranking & MTL | Static history pooling; stage mismatch |
| **5. Sequence & Real-Time** | Behavior attention, GNNs, online train | DIN, SASRec, TransAct, Monolith, LiGNN | Live intent & lifelong sequences | Complex cascades; weak compute scaling |
| **6. Generative & Scaling** | Semantic IDs, scaling laws, MoE + DPO | TIGER, HSTU, Wukong, OneRec, Netflix FM | Power-law scaling; unified retrieve+rank | Serving latency, freshness & long-term RL |

---

[← Back to Topic 08 Index](./README.md) | [Repository Home](../../README.md)
