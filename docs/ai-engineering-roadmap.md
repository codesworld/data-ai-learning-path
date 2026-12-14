# AI engineering roadmap (LLM track)

> Proposed track, not yet adopted. It complements the data path in [roadmap.md](roadmap.md); it does not replace it.
> Target profile: AI engineer who can build, evaluate and explain LLM applications, with enough ML depth to know how they work inside.
> Pace: ~10 hours per week (≈3 h reading, 2 h video, 5 h code). 36 weeks ≈ 8–9 months. Week labels are study blocks, not dates.

**Status:** Not started. No phase, project or evaluation result in this track is claimed as completed.

## Approach

Top-down: first build with LLMs (Phases 1–4), then open the box (Phases 5–7). Each phase produces a project that the next phase builds on, ending in one legaltech capstone.

```mermaid
gantt
    title AI engineering track — 36 weeks at ~10 h/week
    dateFormat  X
    axisFormat  W%s
    section Build with LLMs
    Phase 0 · Python & math       :p0, 0, 3
    Phase 1 · LLM fundamentals    :p1, 3, 6
    Phase 2 · RAG                 :crit, p2, 6, 11
    Phase 3 · Evaluation & LLMOps :crit, p3, 11, 14
    Phase 4 · Agents              :p4, 14, 18
    section Open the box
    Phase 5 · Transformers        :p5, 18, 24
    Phase 6 · Classical ML        :p6, 24, 30
    Phase 7 · Fine-tuning         :p7, 30, 33
    section Ship
    Capstone                      :p8, 33, 36
```

Each phase follows the same loop:

1. Read the phase walkthrough (prepared per phase).
2. Go deeper with the listed resources.
3. Build the phase project and record real results.
4. Summarise the phase in a one-page infographic.

## Relation to the data path

| This track | Overlap in the data path | Suggestion |
|---|---|---|
| Phase 0 · Python & math | Day 08–10 + similarity mini project | Phase 0 **is** Day 08–10: week 1 = Day 08, week 2 = Day 09, week 3 = Day 10 (NumPy + math intuition) |
| Phase 3 · Evaluation | Day 13 (statistics), Day 23–24 (evaluation, AI prototype with fixed eval set) | Phase 3 is the expanded version |
| Phase 6 · Classical ML | Day 21–23 (framing, baseline, evaluation) | Same goals; reuse the scikit-learn work |
| Phase 2, 4, 5, 7 | Not covered (Day 24 is one session) | New material |

## Phase 0 · Python and math foundations (Weeks 1–3)

Goal: process data in Python and build intuition for the math behind embeddings, similarity and gradients.

| Week | Session | Topic |
|---|---|---|
| 1 | [Day 08](../02-python-data/day-08/README.md) | Python fundamentals: types, collections, control flow, comprehensions, deterministic sorting, chunking |
| 2 | [Day 09](../02-python-data/day-09/README.md) | Functions, dataclasses, files (JSON/CSV), exceptions, retries, generators, decorators |
| 3 | [Day 10](../02-python-data/day-10/README.md) | NumPy and math intuition: vectors, cosine similarity, matrix products, softmax, derivatives, gradient descent |

Each session has a lesson, self-checked exercises and reference solutions. Before Phase 1, also do pandas on Olist (Day 11–12) and statistics (Day 13): Phase 3 compares systems with confidence intervals and paired tests.

**Project:** [clause similarity search](../02-python-data/mini-project-similarity/README.md) — cosine similarity matrix and top-k search over 10 contract clauses with hand-made vectors, the core of vector search in Phase 2.

Gate: explain why cosine similarity ignores vector length, with a worked example.

## Phase 1 · LLM fundamentals and API usage (Weeks 4–6)

Goal: understand what an LLM does (next-token prediction) and its limits; get reliable, structured output from APIs.

| Week | Topic | Resource |
|---|---|---|
| 4 | What an LLM is: tokens, context window, temperature, hallucination, cost | *AI Engineering* (Chip Huyen), foundation-model chapters · [Karpathy – Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI) |
| 5 | APIs: messages, streaming, structured output (JSON schema), tool calling | [OpenAI docs](https://platform.openai.com/docs) · [Anthropic docs](https://docs.claude.com) |
| 6 | Prompt engineering: system prompts, few-shot, chain of thought, prompt injection | [Anthropic prompt engineering guide](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview) · [Prompting Guide](https://www.promptingguide.ai) |

**Project:** a CLI that classifies a contract clause (confidentiality, termination, liability, …) and its risk level as JSON. Run it with two providers and compare.

Gate: show one prompt-injection attempt and how the tool handles it.

## Phase 2 · RAG — from naive to Corrective RAG (Weeks 7–11)

Goal: a RAG system over your own PDFs that cites file and page, then upgraded to Corrective RAG. The main project starts here.

| Week | Topic | Resource |
|---|---|---|
| 7 | Embeddings and vector search: sentence-transformers, Chroma / pgvector, HNSW intuition | *Hands-On Large Language Models* (Alammar & Grootendorst), semantic search and RAG chapters · [code repo](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models) |
| 8 | Ingestion: PDF text extraction (PyMuPDF, Docling), chunking strategies, metadata (file, page, clause number) | [Docling](https://github.com/docling-project/docling) · [RAG_Techniques](https://github.com/NirDiamant/RAG_Techniques) |
| 9 | End-to-end naive RAG with citations, using LangChain | [LangChain RAG tutorial](https://python.langchain.com/docs/tutorials/rag/) |
| 10 | Better retrieval: BM25 + hybrid search, reranking, query rewriting, HyDE | [RAG_Techniques](https://github.com/NirDiamant/RAG_Techniques) |
| 11 | Corrective RAG with LangGraph: grade retrieved documents, rewrite the query, fall back to web search | [CRAG paper](https://arxiv.org/abs/2401.15884) · [LangGraph docs](https://langchain-ai.github.io/langgraph/) |

**Project — Contract Assistant v1:** upload 10–20 contract PDFs, ask questions, get answers with file + page citations (Streamlit UI is enough). Add the CRAG flow in week 11.

Gate: for 10 questions, every citation points to a passage that supports the answer.

## Phase 3 · Evaluation and LLMOps (Weeks 12–14)

Goal: connect UI-level content-correctness testing (Playwright, citation checks) to industry metrics and tools, and make the Contract Assistant measurable.

| Week | Topic | Resource |
|---|---|---|
| 12 | Concepts: golden datasets; retrieval metrics (recall@k, MRR); generation metrics (faithfulness, answer relevancy, citation accuracy); LLM-as-judge | *AI Engineering* (Chip Huyen), evaluation chapters |
| 13 | In practice: RAGAS, DeepEval pytest-style tests, promptfoo prompt regression | [RAGAS](https://docs.ragas.io) · [DeepEval](https://github.com/confident-ai/deepeval) · [promptfoo](https://github.com/promptfoo/promptfoo) |
| 14 | End to end: Playwright UI tests + citation validation + GitHub Actions; observability (traces, cost, latency) | [Langfuse](https://langfuse.com/docs) · [LangSmith](https://docs.smith.langchain.com) |

**Project:** a 50-question golden set and an eval suite for retrieval and generation, plus Playwright tests, running in CI on every commit. Change the chunk size and report how the metrics move.

Gate: a CI run that fails when faithfulness drops below a stated threshold.

## Phase 4 · Agents — LangGraph and CrewAI (Weeks 15–18)

Goal: write an agent loop without a framework first, then see how LangGraph and CrewAI abstract it.

| Week | Topic | Resource |
|---|---|---|
| 15 | Tool calling and the agent loop (ReAct) without a framework; workflows vs agents | [Anthropic – Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) |
| 16 | LangGraph: state, nodes, conditional edges, checkpointer, human-in-the-loop | [LangChain Academy – Intro to LangGraph](https://academy.langchain.com) |
| 17 | Multi-agent: supervisor pattern, role-based crews with CrewAI | [CrewAI docs](https://docs.crewai.com) |
| 18 | MCP (Model Context Protocol), agent security (prompt injection), cost and latency control | [modelcontextprotocol.io](https://modelcontextprotocol.io) |

**Project — Legal Research Agent:** answers a question by using the Contract Assistant as a tool, searching the web when needed, and drafting a cited memo that a human approves before it is sent. Apply the Phase 3 eval suite to the agent.

Gate: a trace showing the agent recover from a bad retrieval.

## Phase 5 · Inside LLMs — transformers from scratch (Weeks 19–24)

Goal: write and train a small GPT by hand to close the question of how LLMs work.

| Week | Topic | Resource |
|---|---|---|
| 19 | Neural network basics: neurons, loss, gradient descent, backpropagation | [3Blue1Brown – Neural Networks](https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi) · [Karpathy – Zero to Hero (micrograd)](https://karpathy.ai/zero-to-hero.html) |
| 20 | PyTorch basics: tensors, autograd, training loop | [PyTorch tutorials](https://pytorch.org/tutorials/) · Karpathy – makemore |
| 21 | Tokenization (BPE) | Karpathy – *Let's build the GPT Tokenizer* · *Build a Large Language Model (From Scratch)* (Raschka) |
| 22 | Attention and the transformer architecture | [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) · [Attention Is All You Need](https://arxiv.org/abs/1706.03762) |
| 23 | Writing GPT from scratch | Karpathy – *Let's build GPT* · [LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch) |
| 24 | Pretraining, SFT, RLHF/DPO: how you get from GPT to a chat assistant | Raschka, fine-tuning chapters · [nanoGPT](https://github.com/karpathy/nanoGPT) |

**Project:** train a mini GPT on a small public text corpus (for example public-domain legal texts) and make it generate text. The model will be weak — the goal is to understand every line.

Gate: explain each tensor shape in one forward pass of your model.

## Phase 6 · Classical machine learning (Weeks 25–30)

Goal: know the ML world outside LLMs and decide when a cheap, fast classical model beats an LLM.

| Week | Topic | Resource |
|---|---|---|
| 25 | What ML is: supervised / unsupervised, train/test split, overfitting | *Hands-On Machine Learning* (Aurélien Géron) · [Andrew Ng – ML Specialization](https://www.coursera.org/specializations/machine-learning-introduction) |
| 26 | Regression and regularization | Géron · [scikit-learn user guide](https://scikit-learn.org/stable/user_guide.html) |
| 27 | Classification and metrics: precision, recall, F1, ROC | Géron · scikit-learn model evaluation |
| 28 | Decision trees, random forests, gradient boosting (XGBoost, LightGBM) | Géron |
| 29 | Unsupervised: clustering, PCA; feature engineering | Géron |
| 30 | Practice: Kaggle micro-courses and a starter competition | [Kaggle Learn](https://www.kaggle.com/learn) |

**Project:** a clause risk classifier (TF-IDF + logistic regression) on [CUAD](https://www.atticusprojectai.org/cuad), compared with the Phase 1 LLM classifier on accuracy, cost and latency.

Gate: a defensible recommendation for one of the two, with numbers.

## Phase 7 · Fine-tuning and advanced topics (Weeks 31–33)

Goal: decide between prompting, RAG and fine-tuning for a problem, and fine-tune a small model on your own data.

| Week | Topic | Resource |
|---|---|---|
| 31 | When to fine-tune; LoRA and QLoRA | *AI Engineering* (Chip Huyen), fine-tuning chapter · [Hugging Face LLM Course](https://huggingface.co/learn/llm-course) |
| 32 | Hugging Face transformers, PEFT; fine-tuning a small model with Unsloth | [Unsloth](https://github.com/unslothai/unsloth) |
| 33 | Fine-tuning an embedding model for RAG; local models (Ollama) and serving (vLLM) | [Ollama](https://ollama.com) · [vLLM](https://github.com/vllm-project/vllm) |

**Project:** LoRA fine-tune a small open model (1–8B parameters) on legal Q&A data and compare base vs fine-tuned with the Phase 3 eval suite.

Gate: an eval report showing where fine-tuning helped and where it did not.

## Capstone · Contract Review Assistant (Weeks 34–36)

One legaltech product that combines the phase projects, published on GitHub with a README and a demo video.

| Component | From phase |
|---|---|
| Contract upload, clause extraction, cited Q&A (CRAG) | 2 |
| Clause risk classification (LLM or classical model, chosen by eval) | 1, 6 |
| "Compare this contract to the standard template" agent with human approval | 4 |
| Golden set, LegalBench subset, eval + Playwright tests in CI | 3 |
| Optional: fine-tuned embedding model or local-model option | 7 |

Data: [CUAD](https://www.atticusprojectai.org/cuad) (labelled contracts), [LegalBench](https://github.com/HazyResearch/legalbench) (legal reasoning tasks).

Gate: a reproducible deployment, an architecture diagram, an eval report with limitations, and a short write-up.

## Resource notes

Last checked: 2026-11-03. GitHub repository links were verified to resolve; other links and all book chapter references are still to be verified, in line with [resources.md](resources.md). Each phase walkthrough will verify its own resources before use.
