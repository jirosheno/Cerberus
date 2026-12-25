# Agent.md — CERBERUS (Generative AI Final Project)

> Paste this file at the start of any LLM session to restore full project context.
> Keep replies concise (token budget matters). Ask before assuming.

## 1. Context
- Course: Generative AI, final project. Student: software engineering student (networking/cybersecurity background), Ostim Teknik University, Ankara.
- **Submission deadline: 27 Dec 2026.** Presentations: 29–30 Dec 2026, 20 min per group, **live demo only, no slides**. Everything must work live.
- Notes are kept in **Obsidian, one note per chapter** (10 chapters, see §7).
- Student languages: English and Arabic.

## 2. Project: CERBERUS
**C**ompliance & **E**xposure **R**easoning for **E**nterprise networks, **B**ased on **U**nified **S**ources.

An AI security analyst that answers questions such as *"Which of my critical devices are exposed to actively exploited CVEs, and what should I fix first?"* with a **prioritized, cited remediation report** built from three sources ("three heads"):

| Head | Source | Role |
|---|---|---|
| Law | NIST CSF 2.0, CIS Controls v8, Cisco hardening guide (PDFs, 30–40+ pages total, check licences) | What standards require |
| Inventory | SQLite (synthetic `assets`, `incidents` tables) | What the user owns |
| Threat | NVD CVE API 2.0 + CISA KEV feed (cache responses to JSON) | What is exploited now |

Must also: refuse with "insufficient evidence" when sources lack the answer; always cite sources.

## 3. Mandatory requirements (from teacher's PDF)
1. **Three data sources**: PDF/Word (30–40 pages), structured DB (SQL/NoSQL; a vector DB alone does not count, and a vector DB must also be included), external data API (an LLM API does not count). All must contribute meaningfully.
2. Generative model + embedding model.
3. **≥2 chunking strategies**, implemented and compared.
4. **Reranking** as a real pipeline component, showing results before and after.
5. RAG pipeline: ingestion, chunking, embeddings, vector retrieval, reranking, context construction, grounded answers, citations.
6. **≥2 advanced RAG techniques** (hybrid search, query rewriting, multi-query, contextual retrieval, parent-document, CRAG, self-reflective, adaptive); ≥1 evaluated against a baseline.
7. **Prompt engineering**: ≥2 prompt configurations compared with representative examples.
8. **Generative-model fine-tuning** (SFT/LoRA/QLoRA): base model, dataset (source, size, train/val split), method + hyperparameters, training results, base vs fine-tuned on the same held-out examples, integration in the app. Embedding/classifier fine-tuning, prompting, or using an instruct model as-is does NOT count.
9. **Functional UI** (web/dashboard) showing answers, sources, evidence. A notebook alone is not enough.
10. **Evaluation**: ≥20 questions of varied difficulty (some multi-source); compare chunking, before/after rerank, advanced RAG vs baseline, prompts, base vs fine-tuned, end-to-end quality and grounding. Real quantitative results, plus success and failure examples.
11. Agents/agentic RAG are NOT required.

## 4. Grading (100 pts)
Multi-source integration 10 · Chunking/embeddings/retrieval 15 · Advanced RAG + reranking 20 · Prompt engineering 10 · Fine-tuning 20 · Evaluation 10 · Usability + live demo 5 (plus originality, reproducibility, transparency, responsible AI/privacy/security, efficient resource use).

## 5. Deliverables
Full source (Git repo or ZIP), README with setup, technical report (5–8 pages), evaluation results, fine-tuning code and artifacts, demo instructions.
Presentation structure: problem and value → architecture → live demo → fine-tuning and evaluation → Q&A.

## 6. Planned stack (all open source / free)
- Parsing: Docling (or PyMuPDF)
- Embeddings: BGE-M3 · Reranker: bge-reranker-v2-m3
- Vector DB: Qdrant (or Chroma) · Keyword: rank_bm25 · DB: SQLite
- Orchestration: **Langflow** for the final app flow; experiments and fine-tuning in plain Python notebooks (keep a LangChain-code fallback)
- Fine-tuning: QLoRA via Unsloth on Qwen2.5-1.5B/3B-Instruct (Kaggle/Colab free T4); export LoRA to GGUF
- Serving: Ollama · UI: Gradio · Eval: Ragas + own Precision@K / Recall@K / MRR · Tracing: Langfuse
- Packaging: `docker compose up`, everything runs **locally** for the demo

## 7. Chapter plan (Obsidian notes)
01 Topic and requirements map · 02 Data sources · 03 Ingestion and chunking · 04 Embeddings and retrieval · 05 Reranking · 06 Advanced RAG (hybrid + multi-query, baseline = dense only) · 07 Prompt engineering · 08 Fine-tuning · 09 Evaluation · 10 App, demo and report

## 8. Design decisions so far
- Chunking: recursive ~500/100 vs heading-based; keep the better one.
- Advanced RAG: hybrid search + multi-query (baseline: dense only).
- Fine-tune task: generate a fixed structured report (severity, affected devices, actions, controls, citations) from combined context. Dataset ~400–600 examples drafted with a larger model then hand-checked; hold out ~50 for evaluation.
- Prompts compared: plain vs structured + few-shot + "cite or say insufficient evidence".
- Synthetic inventory data only (privacy). Cache NVD/KEV JSON (NVD rate-limits keyless calls).
- Demo plan: main question → evidence panel (rerank before/after, DB rows, CVE) → no-answer trick question → base vs fine-tuned → eval table. Keep a backup screen recording.

## 9. Status
- [x] Requirements analyzed, project chosen and named
- [ ] System architecture (next step)
- [ ] Chapters 01–10
- Update this section as work progresses.

## 10. Instructions for the LLM
- Be concise; avoid repeating this file back. Give concrete, runnable steps.
- Never invent results; all metrics must come from real experiments. Mock numbers must be labelled as mock.
- Verify licences, API limits and current library versions rather than assuming.
- Flag anything that risks a requirement or the live demo.
