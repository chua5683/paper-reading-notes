# 📚 Paper Reading Notes — LLM, GenAI & Deep Learning

A structured, topic-organized personal knowledge base of AI/ML research paper notes—built to browse cleanly on **GitHub** and cross-link seamlessly in **Obsidian**.

> **Current Collection:** **64 papers & industry digests** across **11 topics** + **11 field evolution guides** + **5 concept deep-dives**  
> **Curated Curricula:** [Ilya Sutskever's Top 30](./reading-lists/ilya-sutskever-30.md) | [RecSys & Search Ranking](./reading-lists/recsys-and-search-ranking.md) | [AI Agent Systems](./reading-lists/ai-agent-systems.md) | [Generative Diffusion](./reading-lists/generative-diffusion.md)

---

## 🗂️ Browse by Topic

| # | Topic | Focus Areas | Notes | Evolution | Index |
| :-: | :--- | :--- | :-: | :--- | :--- |
| 01 | **Foundations & Information Theory** | MDL, Kolmogorov complexity, entropy vs. complexity, universal AI | 6 | [Field Evolution](./topics/01-foundations-and-information-theory/EVOLUTION.md) | [Papers](./topics/01-foundations-and-information-theory/README.md) |
| 02 | **Sequence Modeling & RNNs** | RNNs, LSTMs, non-recurrent dropout, Seq2Seq, Pointer Networks, Sets | 6 | [Field Evolution](./topics/02-sequence-modeling-and-rnns/EVOLUTION.md) | [Papers](./topics/02-sequence-modeling-and-rnns/README.md) |
| 03 | **Attention & Transformers** | Bahdanau alignment, Transformer architecture, Annotated Transformer | 3 | [Field Evolution](./topics/03-attention-and-transformers/EVOLUTION.md) | [Papers](./topics/03-attention-and-transformers/README.md) |
| 04 | **Computer Vision & CNNs** | CS231n, AlexNet, ResNet, Pre-Activation ResNet v2, Dilated Convs | 5 | [Field Evolution](./topics/04-computer-vision-and-cnns/EVOLUTION.md) | [Papers](./topics/04-computer-vision-and-cnns/README.md) |
| 05 | **Memory, Reasoning & Graphs** | Neural Turing Machines, MPNNs, Relation Networks, Relational RNNs | 4 | [Field Evolution](./topics/05-memory-reasoning-and-graphs/EVOLUTION.md) | [Papers](./topics/05-memory-reasoning-and-graphs/README.md) |
| 06 | **Scaling, Systems & LLMs** | GPipe pipeline parallelism, Scaling Laws, GPT-3, Chinchilla | 4 | [Field Evolution](./topics/06-scaling-systems-and-llms/EVOLUTION.md) | [Papers](./topics/06-scaling-systems-and-llms/README.md) |
| 07 | **Generative Models & Diffusion** | Variational Lossy Autoencoder, Latent Diffusion (LDM), DiT, SD3 | 4 | [Field Evolution](./topics/07-generative-models-and-diffusion/EVOLUTION.md) | [Papers](./topics/07-generative-models-and-diffusion/README.md) |
| 08 | **Speech & Multimodal Systems** | Deep Speech 2, end-to-end multimodal perception & HPC scaling | 1 | [Field Evolution](./topics/08-speech-and-multimodal/EVOLUTION.md) | [Papers](./topics/08-speech-and-multimodal/README.md) |
| 09 | **Recommendation Systems** | YouTube DNN, DIN, SASRec, Monolith, TIGER, TransAct, Meta HSTU & Wukong, Kuaishou OneRec, Netflix/Meta/LinkedIn blogs | 11 | [Field Evolution](./topics/09-recommendation-systems/EVOLUTION.md) | [Papers](./topics/09-recommendation-systems/README.md) |
| 10 | **Search & Ranking** | LambdaMART, DPR, SPLADE v2, ColBERTv2, DSI, RankGPT/RankZephyr, Rank1 (2025), Airbnb/Google/DoorDash blogs | 8 | [Field Evolution](./topics/10-search-and-ranking/EVOLUTION.md) | [Papers](./topics/10-search-and-ranking/README.md) |
| 11 | **AI Agent Systems** | ReAct, Toolformer, Reflexion, Voyager, Agentic RAG (Self-RAG/CRAG/Search-R1), Memory (MemGPT/A-MEM/Mem0), Context & Harness Engineering (SWE-agent/Anthropic/OpenAI/MCP), Guardrails, Adaptive/Multimodal Attacks & Safety (Llama Guard 1–4, ShieldGemma, Constitutional Classifiers++, CaMeL, HarmBench) | 12 | [Field Evolution](./topics/11-ai-agent-systems/EVOLUTION.md) | [Papers](./topics/11-ai-agent-systems/README.md) |

---

## 📋 Curated Reading Lists

* **[Ilya Sutskever's Top 30 Papers (LLM & GenAI)](./reading-lists/ilya-sutskever-30.md)** — Complete 30-item checklist (`0/30` read) with suggested 5-phase study order and direct links to notes & papers.
* **[Recommendation Systems & Search Ranking](./reading-lists/recsys-and-search-ranking.md)** — 19 seminal & 2022–2025 frontier papers and industry engineering blogs across RecSys and Search (`0/19` read).
* **[AI Agent Systems](./reading-lists/ai-agent-systems.md)** — 12 thematic modules spanning ReAct, Agentic RAG, Memory, Context & Harness Engineering, Guardrails, Adaptive/Multimodal Attacks & Benchmarks, and Prompt-Injection Safety (`0/12` read).
* **[Generative Diffusion Syllabus](./reading-lists/generative-diffusion.md)** — Roadmap from nonequilibrium thermodynamics and DDPM/DDIM through LDM, DiT, and SD3 (`3/8` read).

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
├── README.md                                  # Main GitHub dashboard & topic directory
├── topics/                                    # Paper notes grouped by research topic
│   ├── 01-foundations-and-information-theory/
│   ├── 02-sequence-modeling-and-rnns/
│   ├── 03-attention-and-transformers/
│   ├── 04-computer-vision-and-cnns/
│   ├── 05-memory-reasoning-and-graphs/
│   ├── 06-scaling-systems-and-llms/
│   ├── 07-generative-models-and-diffusion/
│   ├── 08-speech-and-multimodal/
│   ├── 09-recommendation-systems/
│   ├── 10-search-and-ranking/
│   └── 11-ai-agent-systems/
├── reading-lists/                             # Curated curricula & progress checklists
│   ├── ilya-sutskever-30.md
│   ├── recsys-and-search-ranking.md
│   ├── ai-agent-systems.md
│   └── generative-diffusion.md
├── concepts/                                  # Reusable math & architecture concept notes
├── templates/                                 # Standard Markdown template for new papers
│   └── paper-note-template.md
├── raw_sources/                               # Raw clippings, transcripts, or draft notes
├── docs/                                      # Knowledge-base specification & guidelines
│   └── WIKI_SPEC.md
├── compile_wiki.py                            # Optional Gemini-powered raw-note compiler
└── recommend_paper.py                         # Picks a random unread paper from reading-lists/
```

---

## ✍️ Workflow: How to Maintain This Repo

1. **Read & Annotate a Paper:** Open the paper's note under `topics/<topic>/`, fill in the **My Reading Notes & Takeaways** section, set `status: "read"` in the YAML frontmatter, and check off `[x]` in the topic's `README.md` and `reading-lists/`.
2. **Add a New Paper:** Copy [`templates/paper-note-template.md`](./templates/paper-note-template.md) into the matching `topics/<topic>/` folder (or create a new numbered topic folder like `09-alignment-and-rlhf/`), add a row to that topic's `README.md`, and cross-link related notes.
3. **Get a Weekly Paper Pick:** Run `python3 recommend_paper.py` to randomly pick your next unread paper from `reading-lists/`.
4. **Auto-Compile Raw Notes (Optional):** Drop raw highlights or transcripts into `raw_sources/`, set `GEMINI_API_KEY`, and run `python3 compile_wiki.py` to draft structured Markdown notes following [`docs/WIKI_SPEC.md`](./docs/WIKI_SPEC.md).
