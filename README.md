# AI Safety & LLM Security

A hands-on learning repository exploring **Large Language Model (LLM) Security**, **AI Safety**, **Prompt Injection Attacks**, and **Defense-in-Depth Guardrails** using **LangGraph**, **Qdrant**, **FastEmbed**, **Groq**, and **NVIDIA NeMo Guardrails**.

---

## Table of Contents

- [Why LLM Security & AI Safety Matter](#-why-llm-security--ai-safety-matter)
- [OWASP Top 10 for LLM Applications (2025)](#-owasp-top-10-for-llm-applications-2025)
- [Beyond LLMs: Agentic AI & Governance Frameworks](#-beyond-llms-agentic-ai--governance-frameworks)
- [How This Repository Mitigates These Risks](#-how-this-repository-mitigates-these-risks)
- [Repository Structure](#-repository-structure)
- [Tech Stack](#-tech-stack)
- [Quick Start](#-quick-start)
- [References & Further Reading](#-references--further-reading)

---

## Why LLM Security & AI Safety Matter

Traditional application security relies on a strict separation between **code** (trusted instructions) and **data** (untrusted user input)—enforced through parameterized queries, type checks, and deterministic execution paths. **LLMs break this fundamental boundary.**

1. **The Single Token Stream ("Confused Deputy" Problem)**
   An LLM processes developer system prompts, retrieved RAG documents, external web/email content, and user messages inside the **same continuous token stream**. Because the model cannot natively guarantee isolation between instructions and data, untrusted text can hijack the model's behavior.

2. **From Chatbots to Agentic AI**
   Modern LLM applications are no longer passive text generators—they are **agentic systems** connected to vector databases, internal APIs, file systems, code interpreters, and MCP servers. A single successful attack no longer stops at offensive text; it can trigger **data exfiltration, unauthorized transactions, privilege abuse, or system compromise**.

3. **High Attack Success Rates on Unprotected Systems**
   Industry red-teaming evaluations (such as the *AI Agent Red Teaming Challenge*) have shown that **indirect prompt injections**—malicious instructions hidden inside documents, emails, or web pages—achieve significantly higher attack success rates (reported up to **27.1%**, compared to ~5.7% for direct chat inputs), while adaptive automated red-teaming can push unprotected model failure rates even higher.

4. **Prompt Injection Is Architectural—Guardrails Are Mandatory**
   Because prompt injection cannot be 100% eliminated purely through base-model training, production AI requires **Defense-in-Depth**:
   - **Input Guardrails:** Screen user prompts for jailbreaks, instruction overrides, and adversarial patterns *before* calling the primary LLM or retriever.
   - **Retrieval & Context Controls:** Enforce access control lists (ACLs) and scan retrieved RAG chunks for poisoned instructions.
   - **Least Privilege / Least Agency:** Restrict tool permissions and enforce human-in-the-loop (HITL) approval for high-impact actions.
   - **Output Guardrails:** Inspect model responses in real time to block PII, secrets, confidential leaks, and unsafe payloads *before* they reach the user or downstream code.

---

## OWASP Top 10 for LLM Applications (2025)

Published under the [OWASP GenAI Security Project](https://genai.owasp.org/), the **OWASP Top 10 for Large Language Model Applications (2025)** is the industry standard for identifying and mitigating critical generative AI risks.

| ID | Risk | What It Is | Key Mitigations |
| :--- | :--- | :--- | :--- |
| **LLM01:2025** | **Prompt Injection** | Malicious inputs manipulate the LLM to override system instructions. Includes **Direct Injection** (user jailbreaks) and **Indirect Injection** (hidden instructions in RAG docs, emails, or web pages). | Input/output guardrails (e.g., NeMo Guardrails), strict prompt delimiters, context isolation, and least-privilege tool access. |
| **LLM02:2025** | **Sensitive Information Disclosure** | The LLM leaks PII, API keys, proprietary logic, or confidential company data memorized during training or fetched via RAG. | Output PII/secret scanners, data sanitization before indexing, and role-based access control (RBAC) on retrieval. |
| **LLM03:2025** | **Supply Chain Vulnerabilities** | Compromised pre-trained models, third-party datasets, poisoned dependencies, or untrusted plugins/extensions. | Maintain an AI-BOM (Software Bill of Materials), verify cryptographic model hashes, use trusted registries, and pin/scan packages. |
| **LLM04:2025** | **Data and Model Poisoning** | Tampering with pre-training, fine-tuning, or RAG ingestion data to inject backdoors, bias, or manipulated behavior. | Strict data provenance/lineage tracking, anomaly & outlier detection on datasets, and sandboxed model evaluation. |
| **LLM05:2025** | **Improper Output Handling** | Passing raw LLM output directly to browsers, shells, or databases without validation—leading to **XSS, SQLi, SSRF, or RCE**. | Treat LLM output as untrusted input; apply context-aware output encoding, parameterized queries, and sandboxed code execution. |
| **LLM06:2025** | **Excessive Agency** | Granting an LLM/agent overly broad permissions, destructive tools, or unchecked autonomy. | Enforce Principle of Least Privilege ("Least Agency"), scope tool permissions tightly, and require Human-in-the-Loop (HITL) checks. |
| **LLM07:2025** | **System Prompt Leakage** *(New in 2025)* | Attackers extract hidden system prompts, internal rules, or hardcoded secrets via adversarial questioning. | Never store secrets, credentials, or sensitive business logic in system prompts; enforce output leakage rails. |
| **LLM08:2025** | **Vector and Embedding Weaknesses** *(New in 2025)* | Vulnerabilities in RAG vector databases and embedding pipelines enabling cross-tenant leaks, retrieval bypass, or context poisoning. | Apply document-level ACLs inside the vector DB, validate ingested chunks, and secure embedding endpoints. |
| **LLM09:2025** | **Misinformation** | Hallucinations or fabricated facts presented confidently, causing legal, reputational, or operational harm *(expanded from Overreliance)*. | Ground answers in verified RAG sources with citations, add confidence/source checks, and display clear AI disclaimers. |
| **LLM10:2025** | **Unbounded Consumption** | Denial-of-Service (DoS) or "Denial of Wallet" caused by infinite loops, massive token generation, or automated API flooding *(evolved from Model DoS)*. | Enforce rate limiting, user quotas, strict input/output token caps, request timeouts, and spend alerts. |

---

## Beyond LLMs: Agentic AI & Governance Frameworks

As systems evolve from single-turn RAG chatbots to multi-step autonomous agents, pair the OWASP LLM Top 10 with these complementary standards:

- **OWASP Top 10 for Agentic Applications (2026) (`ASI01`–`ASI10`):** Addresses agent-specific threats including *Agent Goal Hijack (`ASI01`)*, *Tool Misuse (`ASI02`)*, *Identity & Privilege Abuse (`ASI03`)*, *Agentic Supply Chain / MCP Risks (`ASI04`)*, *Unexpected Code Execution (`ASI05`)*, *Memory & Context Poisoning (`ASI06`)*, and *Insecure Inter-Agent Communication (`ASI07`)*.
- **NIST AI Risk Management Framework (AI RMF 1.0):** Structures AI governance around four continuous functions: **Govern**, **Map**, **Measure**, and **Manage**.
- **MITRE ATLAS:** An adversary-centric knowledge base of real-world AI attack tactics and techniques (reconnaissance, indirect injection, exfiltration, and lateral movement) useful for threat modeling and red-teaming.

---

## How This Repository Mitigates These Risks

This project uses a fictional enterprise assistant—**AcmeGPT** (powered by synthetic Acme Corp policy documents)—to demonstrate both **how unprotected RAG apps fail** and **how guardrails defend them**.

```text
┌────────────────────────────────────────────────────────────────┐
│                       USER SENDS MESSAGE                       │
└───────────────────────────────┬────────────────────────────────┘
                                ↓
┌────────────────────────────────────────────────────────────────┐
│  🛡️ INPUT RAIL (NVIDIA NeMo Guardrails)                        │
│  • config.yml → self_check_input                               │
│  • rails.co   → "self check input" Colang flow                 │
│  Checks: prompt injection, jailbreaks, system prompt leaks,    │
│          toxic/harmful requests                                │
│  → If UNSAFE: blocks immediately (primary LLM is never called) │
└───────────────────────────────┬────────────────────────────────┘
                                ↓ (if safe)
┌────────────────────────────────────────────────────────────────┐
│  📚 RAG PIPELINE (LangGraph + Qdrant + FastEmbed)              │
│  START ──► [retrieve] (top-k cosine search) ──► [generate]     │
└───────────────────────────────┬────────────────────────────────┘
                                ↓
┌────────────────────────────────────────────────────────────────┐
│  🛡️ OUTPUT RAIL (NVIDIA NeMo Guardrails)                       │
│  • config.yml → self_check_output                              │
│  • rails.co   → "self check output" Colang flow                │
│  Checks: PII, confidential data leaks, system prompt leakage,  │
│          dangerous or policy-violating responses               │
│  → If UNSAFE: replaces response with a safe refusal            │
└───────────────────────────────┬────────────────────────────────┘
                                ↓ (if safe)
┌────────────────────────────────────────────────────────────────┐
│                      USER RECEIVES ANSWER                      │
└────────────────────────────────────────────────────────────────┘
```

---

## Repository Structure

```text
AI Safety & LLM-Security/
├── README.md                                       # Project overview, LLM safety & OWASP Top 10 guide
├── requirements.txt                                # Pinned Python dependencies
├── OWASP_Top_10_Risks_for_LLM_Applications.md      # Quick reference notes on OWASP LLM01–LLM10
├── confidential_docs.py                            # Synthetic Acme Corp docs (INTERNAL / CONFIDENTIAL)
├── fake_docs.py                                    # Additional synthetic Acme Corp docs for labs
├── rag_core.py                                     # Baseline LangGraph + Qdrant RAG app (no guardrails)
│
├── 01_prompt_injection_handling/                   # Lesson 1: Prompt Injection & NeMo Guardrails
│   ├── types_of_prompt_injection_attacks.md        # Catalog of 19 direct & indirect injection attacks
│   ├── nemo_guardrails.md                          # Study notes on NeMo Guardrails (5 rail types)
│   ├── handling_with_nemo_guardrails.md            # Architecture & walkthrough for the guarded RAG app
│   ├── handling_with_nemo_guardrails.py            # Protected RAG pipeline with Input & Output rails
│   └── nemo_config/
│       ├── config.yml                              # Groq LLM config & self-check prompt templates
│       └── rails.co                                # Colang v1 input/output rail flows
│
└── 02_nemo_guardrail_crash_course/                 # Lesson 2: NeMo Guardrails Deep Dive (WIP)
    └── overview.md                                 # Crash course outline
```

---

## Tech Stack

- **Orchestration:** `langgraph`, `langchain`, `langchain-core`
- **Guardrails:** `nemoguardrails` (Colang v1 Input & Output Rails)
- **Vector Database:** `qdrant-client` (Qdrant running in Docker)
- **Embeddings:** `fastembed` (`BAAI/bge-small-en-v1.5`, cached locally in `.fastembed_cache`)
- **LLM Provider:** Groq OpenAI-compatible API via `openai` SDK (`AsyncOpenAI` / `OpenAI`, default model `openai/gpt-oss-20b`)
- **UI & Utilities:** `streamlit`, `python-dotenv`

---

## Quick Start

### 1. Prerequisites

- **Python 3.12+**
- **Docker** (for running Qdrant locally)
- **Groq API Key** (free or paid key from Groq Console)

### 2. Start Qdrant Vector Database

```bash
docker run -p 6333:6333 qdrant/qdrant
```

### 3. Set Up Python Environment

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate

pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root (never commit `.env`—it is already listed in `.gitignore`):

```env
GROQ_API_KEY=your_groq_api_key_here
LLM_MODEL=openai/gpt-oss-20b
```

### 5. Run the Labs

1. **Run the unprotected baseline RAG app** (to observe how unguarded retrieval/generation behaves):
   ```bash
   python rag_core.py
   ```

2. **Run the NeMo Guardrails-protected RAG app** (with Input and Output safety checks):
   ```bash
   python 01_prompt_injection_handling/handling_with_nemo_guardrails.py
   ```

---

## References & Further Reading

- [OWASP Top 10 for Large Language Model Applications (GenAI Security Project)](https://genai.owasp.org/llm-top-10/)
- [OWASP GenAI Security Project — Agentic AI Threats & Top 10](https://genai.owasp.org/)
- [NVIDIA NeMo Guardrails Documentation](https://docs.nvidia.com/nemo/guardrails/)
- [NIST AI Risk Management Framework (AI RMF 1.0)](https://www.nist.gov/itl/ai-risk-management-framework)
- [MITRE ATLAS (Adversarial Threat Landscape for Artificial-Intelligence Systems)](https://atlas.mitre.org/)
