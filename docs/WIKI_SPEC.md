# LLM Wiki Specification & Compiler Instructions

> **"Obsidian is the IDE. The LLM is the Programmer. The Wiki is the Codebase."**  
> — Inspired by Andrej Karpathy's "Compile, Don't Retrieve" personal knowledge base pattern.

This document defines the schema, guidelines, and behavioral specs for the AI agent (the "Programmer") maintaining this knowledge base. Any agent interacting with this vault must read, adhere to, and execute these guidelines.

---

## 🧠 The Core Philosophy: "Compile, Don't Retrieve"

1. **Active Synthesis:** Standard RAG reads raw documents, answers a question, and forgets. This wiki does the opposite: it compiles raw knowledge *permanently* into clean, interconnected markdown files.
2. **Compounding Asset:** Every new source added to `/raw_sources` should update existing entity files in `/wiki`, strengthen cross-references, flag contradictions, and refine summaries. The knowledge base becomes a compounding intellectual asset.
3. **No Manual Formatting:** The human's job is to throw raw sources into `/raw_sources`. The AI's job is to handle the tedious chore of summarization, categorization, formatting, indexing, and cross-linking.

---

## 📂 Repository Directory Structure

```text
paper_reading/
├── README.md                 # GitHub landing page & topic dashboard
├── topics/                   # Paper reading notes organized by topic (01-... through 11-...)
│   └── <topic>/
│       ├── 00_EVOLUTION.md   # Field progression guide & Mermaid roadmap
│       ├── 01_...md          # Paper notes prefixed in recommended reading order
│       └── README.md         # Topic reading-order table
├── reading-lists/            # Curated curricula & reading progress checklists
├── concepts/                 # Mathematical formulas, core terms, and architectures
├── templates/                # Standard Markdown templates for new paper notes
├── scripts/                  # Automation & validation scripts (recommend, compile, validate)
├── raw_sources/              # Immutable raw inputs (PDFs, notes, transcripts, clippings)
└── docs/WIKI_SPEC.md         # This specifications file (the compiler guidelines)
```

---

## 📝 Page Schema Specifications

All generated notes under `topics/` and `concepts/` must adhere strictly to these schemas.

### 1. Paper Note Schema (`topics/<NN-topic-slug>/`)
Filename format: `NN_<Descriptive-Model-or-Topic-Name>-<Year>.md` (e.g., `04_FlashAttention4-DeepSeek-mHC-and-Engram-2026.md`), where `NN_` is the two-digit reading-order prefix (`01_`–`99_`) and the title slug starts with the model, method, or topic name — **never** a leading year such as `04_2026-...md`. Enforced by `scripts/validate_repo.py`.

```markdown
---
title: "High-Resolution Image Synthesis with Latent Diffusion Models"
authors: ["Robin Rombach", "Andreas Blattmann", "Dominik Lorenz", "Patrick Esser", "Björn Ommer"]
year: 2022
venue: "CVPR"
doi: "https://doi.org/10.1109/cvpr52688.2022.01042"
tags: ["diffusion", "latent-space", "text-to-image"]
---

# High-Resolution Image Synthesis with Latent Diffusion Models

## 📌 Executive Summary
A 2-3 sentence high-level summary of what this paper achieved.

## 🚀 Key Architectural Contributions
* **Latent Space Compression:** Explains VQ-GAN / KL-regularized autoencoders.
* **Cross-Attention Mechanism:** Explains how CLIP text embeddings guide the generation process.

## ⛓️ Connections & Evolution
* **Predecessor:** Evolved directly from [[DDPM-2020]] and deterministic sampling in [[DDIM-2020]].
* **Influence:** Serves as the core architecture for modern open-source models like **Stable Diffusion**.

## 🧐 Contradictions, Gaps, or Critique
* Mention training resource requirements, latent space distortion artifacts, or downstream evaluation bottlenecks.
```

### 2. Concept Page Schema (`concepts/`)
Filename format: `<Concept-Name>.md` (e.g., `Classifier-Free-Guidance.md`)

```markdown
---
tags: ["concept", "conditioning", "mathematics"]
---

# Classifier-Free Guidance (CFG)

## 📖 Definition
A concise, mathematically grounded definition of the concept.

## ⚙️ How It Works
Provide equations, code snippets, or architectural mechanics. For example:
$$\tilde{\epsilon}_\theta(x_t, c) = (1 + w)\epsilon_\theta(x_t, c) - w\epsilon_\theta(x_t, \emptyset)$$

## 🔗 Related Papers & Implementations
* Introduced in [[CFG-2022]] by Jonathan Ho and Tim Salimans.
* Applied extensively in [[LDM-2022]] (Stable Diffusion) to govern prompt adherence.
```

---

## 🛠️ AI Agent Code of Conduct ("The Compiler Rules")

When you are compiling new notes, you must follow these rules:

1. **Establish Bidirectional Links:** When editing or creating a page, use double-bracket notation (e.g., `[[DDPM-2020]]`) to link related files. Ensure you update the referenced file to link back as well (e.g., "See [[LDM-2022]] for its latent evolution").
2. **Merge, Don't Duplicate:** If a raw note talks about "Latent Diffusion" and another talks about "LDM", do not create two concept pages. Merge them into a single, unified page (`Latent-Diffusion.md`) and create a redirect or mention the aliases clearly at the top.
3. **Audit and Lint (The Compiler Check):** Periodically check for:
   * **Dead Links:** Double-bracket links pointing to files that do not exist (flag these or compile stub files).
   * **Contradictions:** If two papers state conflicting mathematical claims, highlight this in both files under a `## ⚖️ Resolved/Unresolved Contradictions` header.
4. **Update the Index:** Keep `/wiki/Index.md` updated with fresh categorizations and a directory map so the vault is easy to navigate in Obsidian.
