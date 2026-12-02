# 📚 Paper Reading Notes — LLM, GenAI, RecSys, Search & AI Agents

A structured, topic-organized personal knowledge base of AI/ML research paper notes and engineering digests—built to browse cleanly on **GitHub** and cross-link seamlessly in **Obsidian**.

Every topic directory is prefixed in **recommended reading order** (`00_EVOLUTION.md` → `01_...`, `02_...`, ...) so you can read any field straight from top to bottom.

> **Current Collection:** **67 papers & industry digests** across **11 balanced topics** + **11 field evolution guides** + **5 concept deep-dives**  
> **Curated Curricula:** [Ilya Sutskever's Top 30](./reading-lists/ilya-sutskever-30.md) | [RecSys & Search Ranking](./reading-lists/recsys-and-search-ranking.md) | [AI Agent Systems](./reading-lists/ai-agent-systems.md) | [AI Safety & Guardrails](./reading-lists/ai-safety-and-guardrails.md) | [Generative Diffusion](./reading-lists/generative-diffusion.md)

---

## 🗂️ Browse by Topic

| # | Topic | Focus Areas | Notes | Evolution | Index |
| :-: | :--- | :--- | :-: | :--- | :--- |
| 01 | **Foundations & Information Theory** | Complexodynamics, MDL, Kolmogorov complexity, universal AI | 6 | [00_EVOLUTION](./topics/01-foundations-and-information-theory/00_EVOLUTION.md) | [Papers](./topics/01-foundations-and-information-theory/README.md) |
| 02 | **Sequence Modeling & RNNs** | RNNs, LSTMs, non-recurrent dropout, Seq2Seq, Pointer Networks, Sets | 6 | [00_EVOLUTION](./topics/02-sequence-modeling-and-rnns/00_EVOLUTION.md) | [Papers](./topics/02-sequence-modeling-and-rnns/README.md) |
| 03 | **Attention & Transformers** | Bahdanau alignment, Transformer architecture, Annotated Transformer | 3 | [00_EVOLUTION](./topics/03-attention-and-transformers/00_EVOLUTION.md) | [Papers](./topics/03-attention-and-transformers/README.md) |
| 04 | **Vision, Speech & Perception** | CS231n, AlexNet, ResNet, ResNet v2, Dilated Convs, Deep Speech 2 | 6 | [00_EVOLUTION](./topics/04-vision-speech-and-perception/00_EVOLUTION.md) | [Papers](./topics/04-vision-speech-and-perception/README.md) |
| 05 | **Memory, Reasoning & Graphs** | Neural Turing Machines, MPNNs, Relation Networks, Relational RNNs | 4 | [00_EVOLUTION](./topics/05-memory-reasoning-and-graphs/00_EVOLUTION.md) | [Papers](./topics/05-memory-reasoning-and-graphs/README.md) |
| 06 | **Scaling, Systems & LLMs** | GPipe pipeline parallelism, Scaling Laws, GPT-3, Chinchilla | 4 | [00_EVOLUTION](./topics/06-scaling-systems-and-llms/00_EVOLUTION.md) | [Papers](./topics/06-scaling-systems-and-llms/README.md) |
| 07 | **Generative Models & Diffusion** | Variational Lossy Autoencoder, Latent Diffusion (LDM), DiT, SD3 | 4 | [00_EVOLUTION](./topics/07-generative-models-and-diffusion/00_EVOLUTION.md) | [Papers](./topics/07-generative-models-and-diffusion/README.md) |
| 08 | **Recommendation Systems** | YouTube DNN, Wide & Deep/DCN V2, DIN, SASRec, Monolith, TransAct, TIGER, Meta HSTU & Wukong, Kuaishou OneRec, Netflix/Meta/LinkedIn blogs | 11 | [00_EVOLUTION](./topics/08-recommendation-systems/00_EVOLUTION.md) | [Papers](./topics/08-recommendation-systems/README.md) |
| 09 | **Search & Ranking** | LambdaMART, DPR, SPLADE v2, ColBERTv2, DSI, RankGPT/RankZephyr, Rank1 (2025), Airbnb/Google/DoorDash blogs | 8 | [00_EVOLUTION](./topics/09-search-and-ranking/00_EVOLUTION.md) | [Papers](./topics/09-search-and-ranking/README.md) |
| 10 | **AI Agent Systems** | ReAct, Toolformer, Reflexion, Voyager, Agentic RAG (Self-RAG/CRAG/Search-R1), Memory (MemGPT/A-MEM/Mem0), Multi-Agent/OSWorld, SWE-agent/Context & Harness Engineering, **RSI & Self-Evolving Agents** (DGM, AlphaEvolve, AZR, SEAL, GEA, AIDE², Skill∞, SEA 2026) | 10 | [00_EVOLUTION](./topics/10-ai-agent-systems/00_EVOLUTION.md) | [Papers](./topics/10-ai-agent-systems/README.md) |
| 11 | **AI Safety, Guardrails & Red-Teaming** | Adaptive & Multi-Turn Attacks (GCG/Crescendo/Attacker Moves 2nd), Multimodal Attacks & HarmBench/StrongREJECT/XSTest, Llama Guard 1–4, LlamaFirewall, ShieldGemma 1–2, WildGuard, Constitutional Classifiers++, Deliberative Alignment, CaMeL | 5 | [00_EVOLUTION](./topics/11-ai-safety-guardrails-and-red-teaming/00_EVOLUTION.md) | [Papers](./topics/11-ai-safety-guardrails-and-red-teaming/README.md) |

---

## 📋 Curated Reading Lists

* **[Ilya Sutskever's Top 30 Papers (LLM & GenAI)](./reading-lists/ilya-sutskever-30.md)** — Complete 30-item checklist (`0/30` read) with suggested 5-phase study order.
* **[Recommendation Systems & Search Ranking](./reading-lists/recsys-and-search-ranking.md)** — 19 seminal & 2022–2025 frontier papers and industry engineering blogs (`0/19` read).
* **[AI Agent Systems](./reading-lists/ai-agent-systems.md)** — 10 modules covering ReAct, Agentic RAG, Memory, Multi-Agent/OSWorld, Context & Harness Engineering, and **2024–2026 RSI / Self-Evolving Agents** (`0/10` read).
* **[AI Safety, Guardrails & Red-Teaming](./reading-lists/ai-safety-and-guardrails.md)** — 5 modules covering offensive adaptive/multimodal red-teaming, open guardrails, Constitutional Classifiers++, and CaMeL (`0/5` read).
* **[Generative Diffusion Syllabus](./reading-lists/generative-diffusion.md)** — Roadmap from thermodynamics & DDPM/DDIM through LDM, DiT, and SD3 (`3/8` read).

---

## 🧩 Cross-Cutting Concepts

Deep-dive reference notes shared across multiple papers live in [`concepts/`](./concepts/README.md):
* [Classifier-Free Guidance (CFG)](./concepts/Classifier-Free-Guidance.md)
* [Cross-Attention](./concepts/Cross-Attention.md)
* [Latent Diffusion](./concepts/Latent-Diffusion.md)
* [Perceptual Compression](./concepts/Perceptual-Compression.md)
* [Post-LDM Developments (2022–2026)](./concepts/Post-LDM-Developments.md)

---

## 📁 Repository Layout

```text
paper_reading/
├── README.md                                       # Main GitHub dashboard & topic directory
├── topics/                                         # Paper notes grouped by topic, ordered 00_ → NN_
│   ├── 01-foundations-and-information-theory/
│   ├── 02-sequence-modeling-and-rnns/
│   ├── 03-attention-and-transformers/
│   ├── 04-vision-speech-and-perception/
│   ├── 05-memory-reasoning-and-graphs/
│   ├── 06-scaling-systems-and-llms/
│   ├── 07-generative-models-and-diffusion/
│   ├── 08-recommendation-systems/
│   ├── 09-search-and-ranking/
│   ├── 10-ai-agent-systems/
│   └── 11-ai-safety-guardrails-and-red-teaming/
├── reading-lists/                                  # Curated curricula & progress checklists
│   ├── ilya-sutskever-30.md
│   ├── recsys-and-search-ranking.md
│   ├── ai-agent-systems.md
│   ├── ai-safety-and-guardrails.md
│   └── generative-diffusion.md
├── concepts/                                       # Reusable math & architecture concept notes
├── templates/                                      # Standard Markdown template for new papers
│   └── paper-note-template.md
├── scripts/                                        # Repo automation & health validation tools
│   ├── recommend_paper.py                          # Picks the next or random unread paper
│   ├── compile_wiki.py                             # Optional Gemini-powered raw-note compiler
│   └── validate_repo.py                            # Checks links, 01_..NN_ naming & frontmatter
├── raw_sources/                                    # Raw clippings, transcripts, or draft notes
└── docs/                                           # Knowledge-base specification & guidelines
    └── WIKI_SPEC.md
```

---

## ✍️ Workflow: How to Maintain This Repo

1. **Read & Annotate in Order:** Open a topic folder, start with `00_EVOLUTION.md`, then read `01_...`, `02_...`, etc. Record insights under **My Reading Notes & Takeaways**, set `status: "read"` in YAML frontmatter, and check off `[x]` in the topic's `README.md` and `reading-lists/`.
2. **Add a New Paper:** Copy [`templates/paper-note-template.md`](./templates/paper-note-template.md) into the matching `topics/<topic>/` folder with the next reading-order prefix (`NN_Short-Title-Year.md`), add a row to that topic's `README.md`, and run `python3 scripts/validate_repo.py`.
3. **Pick Your Next Paper:**
   * Random unread paper across all lists: `python3 scripts/recommend_paper.py`
   * Next sequential unread paper in a specific list: `python3 scripts/recommend_paper.py --list ai-agent-systems --next`
4. **Auto-Compile Raw Notes (Optional):** Drop raw highlights or transcripts into `raw_sources/`, set `GEMINI_API_KEY`, and run `python3 scripts/compile_wiki.py`.
