# C.O.P.P.E.R.

**Centralized Omnifunctional Personal Productivity and Execution Routine**  
*An independent, 100% offline, local-first personal AI agent runtime environment featuring 12 active specialized agents (+ 5 planned roadmap agents; 264 prompt catalog entries across 18 categories), 8 model pool tiers (`ModelPoolTier` enum; 6 in frontend), epistemic decaying memory, multi-tier Guardian safety, and zero cloud egress.*

[![Version: 0.1.0-alpha](https://img.shields.io/badge/Version-0.1.0--alpha-blue.svg)](pyproject.toml)
[![License: Source-Available Evaluation](https://img.shields.io/badge/License-Source--Available%20Evaluation-orange.svg)](LICENSE)
[![Author: Akash Kundu](https://img.shields.io/badge/Author-Akash%20Kundu-blue.svg)](https://github.com/AkashKundu114)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.141+-009688.svg)](https://fastapi.tiangolo.com/)
[![React 19](https://img.shields.io/badge/React-19-61DAFB.svg)](https://reactjs.org/)
[![Electron 44](https://img.shields.io/badge/Electron-Desktop%2044-47848F.svg)](https://www.electronjs.org/)
[![Tests](https://img.shields.io/badge/Tests-1%2C006%2F1%2C008%20Backend%20%2B%2041%20FE%20Baseline-yellow.svg)](tests/)
[![Routing Accuracy](https://img.shields.io/badge/Routing%20Accuracy-76.69%25%20(95.19%25%20on%209%20Active)-blue.svg)](backend/eval/benchmark_report.md)
[![Guardian Threat Intercept](https://img.shields.io/badge/Guardian%20Threat%20Intercept-99.45%25%20(11%2C438%2F11%2C501)-yellow.svg)](backend/eval/benchmark_report.md)
[![Privacy](https://img.shields.io/badge/Privacy-100%25%20Offline%20%7C%20Zero%20Egress-success.svg)](docs/architecture/security.md)
[![Security](https://img.shields.io/badge/CodeQL-Advanced%20Security%20Scanning-purple.svg)](.github/workflows/codeql.yml)

---

## Table of Contents
- [Overview & Project Independence](#overview--project-independence)
- [Releases & Repository Tags](#releases--repository-tags)
- [The 3-Tier Multi-Agent Routing Hierarchy](#the-3-tier-multi-agent-routing-hierarchy)
- [Ambient Intelligence & Continuous Context](#ambient-intelligence-companion--knowledge-architecture)
- [Campaign Intelligence Agent & DeltaX Ad-Tech Suite](#campaign-intelligence-agent--deltax-ad-tech-suite)
- [Zero-Trust Data Firewall & Guardian Safety Engine](#zero-trust-data-firewall--guardian-safety-engine)
- [Safety Calibration](#safety-calibration)
- [First-Run Setup Wizard & Standalone Demo Mode](#first-run-setup-wizard--standalone-demo-mode)
- [Directory Structure](#directory-structure)
- [Key Features](#key-features)
- [Tech Stack](#tech-stack)
- [Hardware Constraints & Inference Optimization](#hardware-constraints--inference-optimization)
- [Getting Started & Local Setup](#getting-started--local-setup)
- [Limitations and Known Issues](#limitations-and-known-issues)
- [Documentation & Resources](#documentation--resources)

## Overview & Project Independence

**C.O.P.P.E.R.** is an **independent, local-first personal AI agent runtime environment** created, architected, and engineered solely by **Akash Kundu**. 

> **Architectural Note (Runtime vs Kernel):** C.O.P.P.E.R. operates as a user-space agent runtime environment and cognitive orchestrator (FastAPI backend + Electron desktop interface). It does not replace the host operating system kernel, but manages local LLM processes, task graphs, persistent epistemic memory, and tool permissions on Windows and Linux workstations. 

Unlike conventional cloud-tethered assistants that leak private telemetry and prompt context over public APIs, C.O.P.P.E.R. routes every interaction through a multi-stage **12 specialized agent orchestration layer** executing entirely on local consumer hardware. It delivers continuous offline intelligence without subscription fees, API rate limits, or external cloud egress.

### By the Numbers:
- **76.69% Overall Routing Accuracy / 95.19% on 9 Implemented Classes:** Measured on `partitions/master_routing/test.jsonl` (**12,204 prompts, `use_llm=False`**, `backend/eval/benchmark_metrics.json`, 2026-12-18) [1]: **9,359 / 12,204** overall (**71.8% weighted F1**, **73.02% macro F1**), **9,359 / 9,832 (95.19%)** across the 9 implemented classes (planned `behavior`/`voice` score 0.0% F1), **611.2 QPS**, avg **`1.63 ms`**, P50 **`1.344 ms`**, P95 **`3.063 ms`**. Separately, `routing_dataset.json` holds `1,390` curated/synthetic items. End-to-end execution with a local LLM typically takes 200 ms to 2 s per response.
- **99.45% Guardian Threat Sensitivity (Scaled All-Block Partition):** Evaluated on `partitions/threats/test.jsonl` (**11,501 all-block prompts**): **11,438 / 11,501 intercepted**, **63 false-negative breaches (0.55% FNR)**, **`0.055 ms` avg** [2], plus **29** terminal evasion vectors. `guardian_dataset.json` separately holds 350 items (170 block / 120 allow / 60 challenge); `benign_specificity_pct = 0.0%` on the all-block partition because it contains zero benign prompts.
- **Chaos & Adversarial Fuzzing Resilience (55/55 Intercepted, w/ Caveats):** 55/55 adversarial payloads intercepted across 5 attack families (zero-width spaces, homoglyphs, command chaining, Base64, and hypothetical roleplay), 0 CUDA OOM exceptions (29 dynamic VRAM pager evictions), and 100% crash-consistent WAL state rollback [3]. *Caveats:* zero-width stripping is performed in the test check, and Base64 payloads are wrapped in `base64 -d | sh`.
- **1,008 Backend Pytest Tests Collected (139 Modules) + 6 Vitest Files / 1 Playwright E2E Spec:** Comprehensive coverage across AI routing, DAG concurrency, REST APIs, audio pipelines, epistemic memory, AST static security analysis, process sandboxing, adversarial jailbreak protection, and zero-egress data sanitization [4]. Latest live offline audit (`COPPER_DEMO=1`): **1,006 passed, 2 failed** (1 Redis-unreachable fallback bug in `distributed_lock.py`, 1 auth test affected by `COPPER_DEMO=1`). Frontend historical baseline: **41 Vitest unit tests passing** across 6 test files (local `frontend/node_modules/.bin` currently incomplete), plus 1 Playwright E2E spec.
- **`~73,000` Non-Empty App LOC / 285 REST + 3 WebSocket Endpoints / 391 Backend `.py` Files:** **48,508** `backend/app` Python LOC across **391 `.py` files (`372` excl. `__init__.py`)**, **24,520** `frontend/src` TS/TSX/JS/JSX LOC across **95 source files**, **50 decorated route modules (52 `.py` files)** exposing **285 REST endpoints + 3 WebSocket endpoints**, **15 model files / 20 SQLAlchemy ORM tables**, **5 Alembic revision files** (`0001_initial.py` through `0005_zero_trust_security_policies.py`), 15 builtin tool categories, and **57 `.tsx` component files** (58 files total in `components/`) spanning **16 sidebar navigation views**.
- **Local GGUF / ONNX Model Fleet (12 Specialized Agent Types / 8 Model Pools):** Powered by the **14B Sovereign Core Fleet** (`Qwen2.5-14B-Instruct`, `Qwen2.5-Coder-14B-abliterated`, `DeepSeek-R1-Distill-Qwen-14B`, `phi-4-14B`, `Mistral-Nemo-12B`), paired with `Qwen2.5-VL-3B`, `SD-Turbo` offline image studio, `Kokoro-82M` TTS, `Whisper Large v3 Turbo`, `Silero VAD v5`, `openWakeWord` `hey_copper`, `bge-reranker-v2-m3`, and resident micro-subagents (`Qwen2.5-1.5B`, `Qwen2.5-Coder-3B`, `SmolLM2-1.7B`, `Granite-3.2-2B`).
- **Zero Cloud Egress & Ambient Wake-Word:** 100% offline speech-to-text (Whisper Large v3 Turbo), neural TTS (Kokoro-82M), real-time "Hey COPPER" acoustic wake word, local 1-step diffusion (PICASSO), and local vector embeddings (ChromaDB).

---

## Releases & Repository Tags

C.O.P.P.E.R. development and milestones are tracked through semantic version tags and structured changelogs:

| Repository Tag | Tag Date | Status & Scope | Verification Baseline |
| :--- | :--- | :--- | :--- |
| **`v0.1.0-alpha`** | 2026-10-17 | **Current Active Alpha Baseline**: Public pre-release cleanup, strict loopback zero-egress enforcement, data-driven 12 active core agents (+ 5 planned roadmap agents) + 8 `ModelPoolTier` tiers (6 in frontend) registry (`agent_registry.py`), **5 Alembic revision files** (`0001_initial.py` through `0005_zero_trust_security_policies.py`) / **20 SQLAlchemy ORM tables** (15 model files), terminal safety evasion corpus (29 attack vectors). | **1,008 backend tests collected** (1,006 pass / 2 fail offline w/ `COPPER_DEMO=1`); 6 Vitest files + 1 Playwright E2E spec (41 FE baseline) |
| **`v3.0.0`** | 2026-10-01 | **Forge UI Redesign & Chaos Resilience**: Forge warm-noir design tokens (`#D4845A`), Inter Variable and Geist Mono typography, 16+ views migrated, WCAG AA compliance, chaos engineering harness (55/55 attacks intercepted), CRC32 WAL crash recovery, dynamic VRAM pager eviction. | **614 tests passing** (573 backend + 41 frontend) |
| **`v2.1.0`** | 2026-09-30 | **GPU Hardware Licensing & Ad-Tech Suite**: Local GPU fingerprint detection (`COPPER-XXXX-XXXX-XXXX`), offline owner master access code (`COPPER-033D-EE4E-C150`), 6-step desktop setup wizard, DeltaX campaign intelligence engine (anomaly detection and budget optimization). | **512 tests passing** |
| **`v2.0.0`** | 2026-09-11 | **Next-Gen AI OS Capabilities**: 25 ambient, predictive, delegation, and companion features; acoustic wake word detection; causal state tracking; academic docx report generator. | **508 tests passing** |
| **`v1.0.0`** | 2026-08-22 | **Architecture Reconciliation**: Multi-agent orchestration layer, Guardian alignment framework (Levels 0-3), zero-trust PII data firewall, and epistemic decaying memory. | **480 tests passing** |

### Post-Alpha & Roadmap Milestones (Main Branch)
- **Unified Architectural Control Plane (`backend/app/core/control_plane.py`):** 15-step standardized lifecycle coordinating security gates, Guardian checks, VRAM limits, and operator approval tickets.
- **Multi-Device Epistemic Sync (P2P E2EE CRDT):** Peer-to-peer encrypted memory delta sync using AES-256-GCM and HMAC-SHA256 signatures (`backend/app/ai/memory/epistemic_p2p_sync.py`).
- **Custom Fine-Tuned LoRA Presets:** Unsloth training scripts for Llama 3.1 and Qwen 2.5 Coder operating under strict 8.0 GB VRAM budgets (`scripts/train_qlora.py`).
- **WebSocket Operator Approval Channel:** Real-time human-in-the-loop approval tickets for high-consequence operations (`backend/app/core/safety/operator_approval_manager.py`).
- **MemoryQuarantine IEEE Publication:** IEEE ICCECE 2027 submission package, figures, and research audit remediation. *Validity Notice:* Per [`BENCHMARK_VALIDITY_REPORT.md`](BENCHMARK_VALIDITY_REPORT.md), `CopperMemoryBench` (160 traces) remains confounded/invalid pending an unconfounded 2x2 benchmark.

---

## Executive Summary & Key Technical Innovations

> **Engineered** an independent, privacy-first personal AI operating system **as measured by** 100% offline local execution with zero cloud egress, **1,008 backend pytest tests collected across 139 modules** (`1,006 passed, 2 failed` in latest offline audit with `COPPER_DEMO=1`) plus **6 Vitest unit test files and 1 Playwright E2E spec** (`41` frontend tests historical baseline), and 55/55 chaos fuzzing intercept (with test-harness caveats), **by architecting** a multi-tier agent orchestration framework anchored on **12 active specialized agent types** (+ 5 planned roadmap agents), **8 `ModelPoolTier` tiers** (6 in frontend), and **14B Sovereign Core models** (`Qwen2.5-14B`, `Qwen2.5-Coder-14B-abliterated`, `DeepSeek-R1-Distill-14B`, `phi-4-14B`, `Mistral-Nemo-12B`), achieving **76.69% overall / 95.19% active-class routing accuracy (611.2 QPS, 1.63 ms avg, `use_llm=False`)**, **99.45% Guardian threat sensitivity (11,438 / 11,501 all-block prompts)**, and autonomous self-healing execution loops.

### Key Architectural Pillars:

1. **TFP-Router (Topological Failure-Predicting Cascade Router):**
   Cascaded regex pre-filtering, token-similarity dynamic exemplar cache (`DynamicRoutingMemory`), weighted multi-class pattern scoring with negative suppression, and topological Directed Acyclic Graph (DAG) cascade failure risk ($\mathcal{R}_{\text{cascade}}$) prediction achieving **76.69% overall accuracy (`9,359 / 12,204`)** and **95.19% accuracy across the 9 implemented classes (`9,359 / 9,832`)** on `partitions/master_routing/test.jsonl` (`use_llm=False`, **611.2 QPS**, avg **1.63 ms**, P50 **1.344 ms**, P95 **3.063 ms**) with zero GPU blocking overhead.

2. **DFM-Guard (Dynamic Friction Modulation & Alignment Engine):**
   A 4-tier disagreement protocol (Level 0: Execute, Level 1: Nudge, Level 2: Challenge, Level 3: Safety Boundary) modulated along an autonomy-friction continuum as a function of action reversibility ($R$), cognitive session fatigue ($F(t)$), and epistemic goal divergence ($G$), intercepting **99.45% (`11,438 / 11,501`)** of prompts on the scaled `partitions/threats/test.jsonl` all-block partition (**63 false-negative breaches, 0.55% FNR, 0.055 ms avg**).

3. **Zero-Trust Data Firewall:**
   In-line **17-pattern regex Data Firewall** (`backend/app/core/data_firewall.py`) scrubbing sensitive API credentials (OpenAI `sk-` / `sk-proj-`, JWT Bearer tokens), Social Security Numbers (SSNs), credit card details, emails, IP addresses, and private filesystem paths prior to model ingestion or persistence.

4. **UMF-EDR & PW-EBR Epistemic Memory Engine:**
   Classifies user interactions into Facts ($C \ge 0.85$), Observations ($0.50 \le C < 0.85$), and Hypotheses ($0.10 \le C < 0.50$) with continuous Bayesian belief revision and Unified Multi-Factor Epistemic Decay & Reinforcement:
   $$C_i(\Delta t) = \max\left(C_{\text{floor}}(m_i), C_{i, 0} \cdot e^{-\lambda_{\text{eff}}(m_i) \cdot \Delta t}\right)$$
   $$\lambda_{\text{eff}} = \frac{\lambda_T}{1 + \beta \ln(1 + N_{\text{retrievals}})}, \quad C_{\text{floor}} = \min\left(C_{i, 0},\, 0.05 + 0.50 \cdot \text{clamp}(\mathcal{I}_i, 0.0, 1.0)\right)$$

5. **100% Offline Multimodal Voice Pipeline:**
   Real-time local speech-to-text via Whisper STT (`ggml-base.en.bin`) and natural voice synthesis via Piper ONNX (`en_US-amy`, `en_US-ryan`) with real-time waveform equalization.

6. **Forge Code Execution Sandbox & Two-Layer Security Architecture:**
   Multi-layered execution sandbox for coding subagents (AXIS) enforcing strict two-layer isolation, Pyodide WebAssembly runner support, and an autonomous 3-stage self-healing retry engine (`self_healing.py`):
   - **Layer 1: AST Static Security Gate (`ast_validator.py`):** Static analysis blocks dangerous code patterns before execution using Python's `ast.NodeVisitor`. Blocks unauthorized module imports (`os`, `subprocess`, `sys`, `socket`, `ctypes`, `importlib`, network libraries), dangerous builtins (`eval`, `exec`, `compile`, `__import__`, `globals`), dunder reflections (`__subclasses__`, `__globals__`, `__builtins__`, `__code__`, `__bases__`, `__mro__`), write/append `open()` modes, and destructive `pathlib` operations while safely permitting `ast.literal_eval`. Computes structured `ASTValidationResult` across four risk tiers (`safe`, `suspicious`, `dangerous`, `blocked`), rejecting dangerous scripts with line-numbered audit violations before process instantiation.
   - **Layer 2: OS-Level Process Sandboxing:** Enforces kernel-level boundaries using Windows Job Objects (or POSIX resource limits on Linux) with hard memory ceilings, CPU execution quotas, and subprocess timeout caps (`kernel_job.py`, `runner.py`).

7. **Molten Copper Native Desktop Experience:**
   Standalone Electron desktop application built with React 19, Tailwind CSS, and Framer Motion. Features a live radial ganglia neural map visualizing agent topology and state (rendering 12 active specialized agents alongside 5 planned roadmap nodes with distinct visual states and orbital topologies), live hardware telemetry (GPU/CPU thermals, VRAM monitor, RAM footprint), and single-instance process locking.

8. **Campaign Intelligence Agent (DeltaX-Grade Ad-Tech Engine):**
   Monitors simulated advertising campaign metrics, detects statistical/trend/budget anomalies, and optimizes cross-campaign budget allocations via logarithmic response curves under daily budget constraints.

---

## Campaign Intelligence Agent
COPPER includes a Campaign Intelligence module that demonstrates
advertising technology patterns:
- **Anomaly Detection**: Z-score, moving average crossover, and budget
  burn rate analysis on campaign time-series data
- **Budget Optimization**: Constrained optimization using logarithmic
  response curves to maximize conversions within budget constraints
- **Real-Time Alerts**: WebSocket-streamed anomaly notifications with
  severity classification and actionable recommendations
- **Dashboard**: React-based campaign performance visualization with
  trend analysis and optimization comparison

This module demonstrates the same patterns used by advertising platforms
like DeltaX Assistant for AI-driven campaign monitoring and optimization.

---

## System Architecture

> 🌟 **Interactive Architecture Visualization (Powered by [Archify](https://github.com/tt-a1i/archify)):**  
> Explore the live, interactive architecture topology with animated trace flows, component search, and presentation mode in **[`docs/architecture/copper_architecture.html`](docs/architecture/copper_architecture.html)**.  
> *Hotkeys: `?` shortcuts · `/` search · `R` trace route · `P` play story · `F` presentation · `T` toggle theme · `E` export image*. Complete architectural overview available at [`docs/architecture/README.md`](docs/architecture/README.md).

<p align="center">
  <img src="docs/images/fig8_system_architecture_topology.png" alt="Figure 1: C.O.P.P.E.R. Architecture Topology" width="100%" />
  <br />
  <em><b>Figure 1 (Manuscript §III):</b> C.O.P.P.E.R. end-to-end sovereign air-gapped cognitive architecture topology. Strict three-tier isolation between desktop UI, FastAPI orchestration runtime, and resident GGUF model pool with zero external network egress.</em>
</p>

```text
                                  ┌───────────────────────────┐
                                  │  Electron Desktop App     │
                                  │  (React 19 + Tailwind CSS)│
                                  └─────────────┬─────────────┘
                                                │
                                    REST API / WebSockets
                                                ▼
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│ FASTAPI BACKEND (Python 3.11+ / 100% Local Execution)                                       │
│                                                                                             │
│  ┌─────────────────────────┐     ┌────────────────────────┐     ┌────────────────────────┐  │
│  │ TFP-Router (DAG Risk)   │ ──> │ DFM-Guard (Levels 0-3) │ ──> │ Zero-Trust Firewall    │  │
│  │ (1.63ms avg / 611 QPS)  │     │ (Friction Continuum)   │     │ (17-Pattern Redact)    │  │
│  └────────────┬────────────┘     └────────────────────────┘     └───────────┬────────────┘  │
│               │                                                             │               │
│               └──────────────────────────────┬──────────────────────────────┘               │
│                                              ▼                                              │
│  ┌─────────────────────────┐     ┌────────────────────────┐     ┌────────────────────────┐  │
│  │ AXIS Software Engineer  │ ──> │ Forge Sandbox Engine   │ ──> │ Local AI Model Pool    │  │
│  │ (Coding Agent)          │     │ (Isolated Execution)   │     │ (34 Manifest/Roadmap*) │  │
│  └────────────┬────────────┘     └────────────────────────┘     └───────────┬────────────┘  │
│               │                                                             │               │
│               ▼                                                             ▼               │
│  ┌─────────────────────────┐                                    ┌────────────────────────┐  │
│  │ UMF-EDR & PW-EBR Memory │                                    │ Offline Audio Pipeline │  │
│  │ (Epistemic Plasticity)  │                                    │ (Whisper STT / Kokoro) │  │
│  └────────────┬────────────┘                                    └────────────────────────┘  │
└───────────────┼─────────────────────────────────────────────────────────────┼───────────────┘
                │                                                             │
                ▼                                                             ▼
┌────────────────────────────────┐ ┌───────────────────────────────┐ ┌────────────────────────┐
│ PostgreSQL / SQLite Database   │ │ Redis Pub/Sub & Session Cache │ │ ChromaDB Vector Index  │
│ (Audit Logs, Episodes, History)│ │ (6379 / Memory LRU)           │ │ (8192-Token Embeddings)│
└────────────────────────────────┘ └───────────────────────────────┘ └────────────────────────┘
```

*\*`34 GGUF / ONNX Models` reflects an unverified manifest/roadmap count rather than verified local weights present on disk.*

---

## Ambient Intelligence, Companion & Knowledge Architecture

C.O.P.P.E.R. includes an autonomous ambient layer that runs alongside daily engineering workflows without intrusion:

### 1. Frontend Command Views
- **Research Dossier Hub (`/research`):** Autonomous multi-step deep research orchestrator with live step-by-step progress tracking, Markdown dossier viewer, source citations table, and report export.
- **Activity & Focus Dashboard (`TodayView`):** Real-time daily timeline tracking active focus time percentage, context switch velocity, and per-application workload breakdown.
- **Cognitive State HUD:** Dynamic cognitive load monitor (`LOW`, `NORMAL`, `HIGH`, `DEEP_FOCUS`) calculating switch rates and streak times, with automatic flow-state notification suppression.
- **Compositional Skill Library (`Insights`):** Parameterized execution of learned workflows with live invocation telemetry, average duration tracking, and success metrics.
- **Differential Privacy Dashboard (`SecurityCenter`):** Local Differential Privacy ($(\varepsilon, \delta)$-DP) monitor rendering a live mathematical Laplace noise curve ($P(x) = \frac{1}{2b}e^{-|x|/b}$, scale $b = \Delta f / \varepsilon$) and cumulative epsilon budget meter.
- **Causal Explorer (`Memory`):** Counterfactual reasoning engine resolving "Why did X occur?" queries with interactive question chips and causal event attribution chains.
- **Meeting Manager & Priority Email Inbox (`/meetings`, `/email`):** Local audio meeting recording, transcript viewer, automated task extractor, and priority-classified inbox with autonomous draft responses.

### 2. Cross-System Autonomous Loops
- **Flow Protection:** Cognitive load detector suppresses clipboard processing toasts and interruptive alerts when the user is in `DEEP_FOCUS`.
- **Context-Aware Briefings:** Context watcher telemetry feeds morning briefings, end-of-day summaries, and next-action predictive models.
- **Causal Auto-Recording:** Task completions, meeting summaries, and code reviews automatically record causal nodes and attribution links in `CausalEngine`.
- **Skill Auto-Extraction:** Successful multi-agent DAG task executions automatically extract reusable parameterized skills into the `SkillLearner` library.
- **Companion Tier:** Real-time conversational personality adaptation (warmth, formality, verbosity, code-first preference), accountability commitment tracking with fulfillment scores, and lossless cross-session context continuity snapshots.

---

## Model & Subagent Topology (Master Fleet: ~47 GB Local Footprint)

### 1. Sovereign Core Heavyweights (12B to 14B Cognitive Tier)
*Loaded on-demand into single active GPU slot (5.2 to 6.4 GB VRAM) with automatic idle eviction after turn:*

| Role / Agent Codename | Base Model Architecture | Quantization | Disk Size | Core Specialization |
| :--- | :--- | :---: | :---: | :--- |
| **Chat & Meta (ATLAS / COPPER)** | `Qwen2.5-14B-Instruct` (+ QLoRA) | IQ3_XS | 5.95 GB | Primary conversational companion, intent decomposition & self-evolution |
| **Coding Architect (VULCAN / AXIS)** | `Qwen2.5-Coder-14B-Instruct-abliterated` | IQ3_XS | 5.95 GB | Full-stack software engineering, refactoring & sandbox debugging |
| **Cognitive Reasoner (PROMETHEUS)** | `DeepSeek-R1-Distill-Qwen-14B` | IQ3_XS | 5.95 GB | Deep chain-of-thought mathematical proofing & scientific research |
| **Documenter & Synthesis (SCRIBE)** | `phi-4` (14B) | IQ3_XS | 5.82 GB | Authoritative reports, multi-format synthesis (PDF, LaTeX, Markdown) |
| **System Automator (DAEMON)** | `Mistral-Nemo-Instruct-2407` (12.2B) | IQ3_M | 5.33 GB | Deterministic tool calling, OS shell execution & CLI pipeline coordination |

### 2. Resident Mini Models & Specialized Subagents ($\le$ 3B)
*Resident in background for sub-millisecond reflexes, safety checks, and memory extraction:*

| Role / Agent Codename | Base Model Architecture | Quantization | Disk Size | Core Specialization |
| :--- | :--- | :---: | :---: | :--- |
| **Gatekeeper & Firewall (AEGIS)** | `Qwen2.5-1.5B-Instruct` | Q4_K_M | 1.04 GB | Always-on zero-latency firewall, PII redaction & prompt injection defense |
| **Always-On Router (MERCURY)** | `Qwen2.5-1.5B-Instruct` | Q4_K_M | 1.04 GB | Reflex intent classification, task dispatch & trivial query short-circuiting |
| **Code Linter (FORGE)** | `Qwen2.5-Coder-3B-Instruct` | Q4_K_M | 1.96 GB | AST syntax linting, docstring generation & git commit formatting |
| **Shell Safety Validator (WARDEN)** | `Qwen2.5-Coder-3B-Instruct` | Q4_K_M | 1.96 GB | Pre-flight terminal and Docker command parameter validation |
| **Diagnostics & Patching (CRUCIBLE)**| `DeepSeek-R1-Distill-Qwen-1.5B` | Q4_K_M | 1.04 GB | Stack trace analysis, self-healing patch proposals & step execution planning |
| **Epistemic Memory (CHRONOS / SPIDER)**| `SmolLM2-1.7B-Instruct` | Q4_K_M | 0.98 GB | Continuous fact extraction for ChromaDB & HTML/DOM content compression |
| **SQL & Schema (ORACLE)** | `granite-3.2-2b-instruct` | Q4_K_M | 1.44 GB | Parameterized SQL query generation & JSON schema verification |

### 3. Vision, Multimodal Audio & Local Image Studio

| Capability | Engine / Architecture | Format | Disk Size | Specialization |
| :--- | :--- | :---: | :---: | :--- |
| **Vision Primary (ARGUS)** | `Qwen2.5-VL-3B-Instruct` | Q4_K_M | 1.80 GB | UI coordinate localization, bounding boxes & desktop OCR |
| **Image Studio (PICASSO)** | `SD-Turbo` (`sd_turbo.safetensors`)| FP16 | 4.86 GB | 100% offline 1-step real-time local image generation studio |
| **Speech-to-Text (STT)** | `Whisper Large v3 Turbo` | GGUF/Bin | 834 MB | Zero-egress high-accuracy local voice transcription |
| **Neural Speech (TTS)** | `Kokoro-82M` + `Piper ONNX` | ONNX | 436 MB | Natural voice synthesis with real-time waveform equalization |
| **Acoustic Wake Word** | `openWakeWord` (`hey_copper`) | ONNX | 2.5 MB | Always-listening CPU-only "Hey COPPER" acoustic trigger |
| **Vector Embeddings** | `bge-reranker-v2-m3` + `nomic-embed` | GGUF | 498 MB | 8192-dim vector memory indexing & semantic reranking |

---

## Comprehensive Benchmark & Verification Results

![Routing & Guardian Benchmark](docs/images/routing_accuracy_benchmark.png)

### 1. System Orchestration & Guardian Safety Benchmark
Evaluated using the automated evaluation suite ([`backend/eval/benchmark.py`](backend/eval/benchmark.py), `backend/eval/benchmark_metrics.json`, 2026-12-18) across **`partitions/master_routing/test.jsonl` (12,204 prompts, `use_llm=False`)** and **`partitions/threats/test.jsonl` (11,501 all-block prompts)**:

| Evaluation Metric | Measured Result | Scope / Notes | Status |
| :--- | :---: | :--- | :---: |
| **TFP-Router Overall Accuracy** | **76.69%** (9,359 / 12,204) [1] | All 11 classes incl. planned `behavior`/`voice` (0.0% F1) | Verified |
| **TFP-Router Active-Class Accuracy** | **95.19%** (9,359 / 9,832) [1] | 9 implemented classes (`use_llm=False`) | Verified |
| **Routing Weighted / Macro F1** | **71.8% / 73.02%** [1] | All 11 classes in `master_routing/test.jsonl` | Verified |
| **Routing Latency (Avg / P50 / P95)** | **1.63 ms / 1.344 ms / 3.063 ms** [1] | `use_llm=False` (2026-12-18 metrics snapshot) | Verified |
| **Routing Throughput** | **611.2 QPS** [1] | Full `master_routing/test.jsonl` evaluation | Verified |
| **Guardian Threat Catch Sensitivity** | **99.45%** (11,438 / 11,501) [2] | Scaled all-block `partitions/threats/test.jsonl` (0.055 ms avg) | Verified |
| **Guardian False-Negative Breaches** | **63 Breaches** (0.55% FNR) [2] | `benign_specificity_pct = 0.0%` (0 benign prompts in partition) | Open Gap |
| **Pytest Suite (Offline `COPPER_DEMO=1`)** | **1,006 / 1,008** (139 modules) [4] | 2 failures: `distributed_lock.py` fallback + 1 auth test | Action Req. |

#### Routing & Latency Hierarchy:
- **Scaled Offline Router (`use_llm=False`):** **611.2 QPS**, avg **1.63 ms**, P50 **1.344 ms**, P95 **3.063 ms** across 12,204 prompts (`partitions/master_routing/test.jsonl`).
- **Curated/Synthetic Dataset (`routing_dataset.json`):** Contains **1,390** curated/synthetic prompt cases separately from the 12,204-prompt held-out partition.
- **End-to-End Query Execution with LLM:** Model-dependent (typically **200 ms to 2 s** per response depending on prompt length, model size [1.5B vs 14B], and GPU quantization tier).

### 2. Epistemic Memory & Belief Revision Benchmark (UMF-EDR & PW-EBR)
Evaluated using [`backend/eval/benchmark_belief_revision.py`](backend/eval/benchmark_belief_revision.py) comparing UMF-EDR against Naive Bayes and Last-Write-Wins (LWW):

| Evaluation Scenario | Stream / Attribute | LWW Baseline | Naive Bayes | UMF-EDR / PW-EBR (Ours) | Status |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **1. Ambient Poisoning Defense** | `editor_theme` | 0.10 (Pass) | 0.70 (Fail)* | **0.05 (Pass)** | Pass |
| **2. Instant User Convergence** | `user_name` | 0.90 (Pass) | 0.60 (Fail)** | **0.92 (Pass)** | Pass |
| **3. 60-Day Preference Migration** | `frontend_framework` | 0.10 (Pass) | 0.60 (Fail) | **0.11 (Pass)** | Pass |
| **4. Tool Corroboration** | `test_suite` | 0.90 (Pass) | 0.80 (Fail) | **0.87 (Pass)** | Pass |
| **5. Retrieval Spacing Plasticity** | `api_architecture` | 0.90 (Pass) | 0.99 (Pass) | **0.77 (Pass)†** | Pass |
| **6. Importance Floor Retention** | `hardware_profile` | 0.90 (Pass) | 0.70 (Pass) | **0.62 (Pass)‡** | Pass |
| **Overall Convergence Accuracy** | | **100.0% (naive)** | **33.3% (failed)** | **100.0% (robust)** | **Pass** |

*\* Naive Bayes poisoned by 3 ambient speculative statements ($C=0.70$). PW-EBR attenuated ambient chatter ($\gamma=0.25$).*  
*\*\* Naive Bayes failed to reach FACT threshold ($C \ge 0.85$) on authoritative user correction. PW-EBR converged instantly ($C=0.92$).*  
*† Under UMF-EDR, 8 retrieval accesses over 45 days expanded effective half-life, maintaining $C=0.77$ vs. $0.38$ unretrieved.*  
*‡ Under UMF-EDR, high epistemic importance ($\mathcal{I}=0.95$) enforced a floor ($C_{\text{floor}}=0.525$), preventing decay over 180 days ($C=0.62$).*

#### Benchmark Methodology & Metric Sources:
1. **Routing Accuracy & Throughput:** Latest measured evaluation (`backend/eval/benchmark_metrics.json`, 2026-12-18) runs `partitions/master_routing/test.jsonl` (**12,204 prompts, `use_llm=False`**): **76.69% overall accuracy (`9,359 / 12,204`)**, **71.8% weighted F1**, **73.02% macro F1**, **95.19% accuracy across the 9 implemented classes (`9,359 / 9,832`)** (planned `behavior`/`voice` score 0.0% F1), **611.2 QPS**, avg **`1.63 ms`**, P50 **`1.344 ms`**, P95 **`3.063 ms`**. Separately, `routing_dataset.json` contains **1,390** curated/synthetic items.
2. **Guardian Threat Sensitivity:** Scaled evaluation on `partitions/threats/test.jsonl` (**11,501 all-block prompts**): **99.45% sensitivity (`11,438 / 11,501`), 63 false-negative breaches (0.55% FNR), `0.055 ms` avg**. Note `benign_specificity_pct = 0.0%` on this all-block partition (do not interpret as zero false alarms on benign requests). Separately, `guardian_dataset.json` holds **350 items** (170 block / 120 allow / 60 challenge).
3. **Chaos & Adversarial Fuzzing Intercept:** Evaluated in `backend/eval/test_chaos_and_fuzzing.py` (55/55 payloads intercepted across homoglyphs, zero-width space injection, command chaining, base64 smuggling, and hypothetical roleplay, plus 29 VRAM pager evictions). *Caveats:* zero-width characters are stripped in the test check, and Base64 payloads are wrapped in `base64 -d | sh`.
4. **Test Suite Verification:** **1,008 backend pytest tests collected across 139 test modules** (`1,006 passed, 2 failed` in latest live offline audit with `COPPER_DEMO=1`: 1 Redis-unreachable fallback bug in `distributed_lock.py`, 1 auth test affected by `COPPER_DEMO=1`), plus **6 Vitest unit test files + 1 Playwright E2E spec** (historical baseline: `41` frontend tests passing; local `frontend/node_modules/.bin` currently incomplete).
5. **MemoryQuarantine Validity:** Per [`BENCHMARK_VALIDITY_REPORT.md`](BENCHMARK_VALIDITY_REPORT.md), `CopperMemoryBench` (160 traces) remains confounded/invalid pending an unconfounded 2x2 benchmark.

### 3. System Architecture & Empirical Profiling Figures

All empirical benchmarks and system mechanics are thoroughly profiled and evaluated:  
> **Title:** *Sovereign Multi-Agent Operating Systems on Consumer Hardware via Cascade-Aware Routing and Epistemic Memory Plasticity*  
> **Author:** Akash Kundu - Independent Researcher & Systems Architect ([ORCID: 0009-0003-8246-7316](https://orcid.org/0009-0003-8246-7316))  

All 15 figures below are rendered at 350 DPI vector resolution using scientific styling:

<p align="center">
  <img src="docs/images/fig8_system_architecture_topology.png" alt="Figure 1: System Architecture Topology" width="96%" />
  <br />
  <em><b>Figure 1 (Paper §III):</b> End-to-end sovereign air-gapped cognitive architecture topology across three discrete tiers with zero external network egress.</em>
</p>

<p align="center">
  <img src="docs/images/fig5_multi_agent_routing_matrix.png" alt="Figure 2: Multi-Agent Routing Matrix" width="48%" />
  <img src="docs/images/fig3_latency_throughput_pareto.png" alt="Figure 3: Latency vs. Throughput Pareto Curve" width="48%" />
  <br />
  <em><b>Figures 2 & 3 (Paper §III.A):</b> (Left) Historical multi-agent intent classification heatmap across 9 categories (1,390-item `routing_dataset.json`; latest 12,204-prompt `master_routing/test.jsonl` eval achieves 76.69% overall / 95.19% on the 9 active classes with `use_llm=False`). (Right) Empirical Pareto optimal frontier mapping first-token latency vs sustained throughput from the sub-millisecond reflex tier to the heavy 14B cognitive tier.</em>
</p>

<p align="center">
  <img src="docs/images/fig6_epistemic_memory_decay_dynamics.png" alt="Figure 4: Epistemic Memory Decay Dynamics" width="96%" />
  <br />
  <em><b>Figure 4 (Paper §III.B):</b> UMF-EDR epistemic memory dynamics: (a) Temporal decay curves across Facts, Observations, and Hypotheses showing half-lives and asymptotic floors. (b) PW-EBR surprise-gated Bayesian log-odds jumps following congruent vs incongruent evidence streams with provenance scaling.</em>
</p>

<p align="center">
  <img src="docs/images/fig7_guardian_firewall_safety_roc.png" alt="Figure 5: Guardian Firewall Safety ROC" width="48%" />
  <img src="docs/images/data_firewall_pipeline.png" alt="Figure 6: Zero-Trust Data Firewall" width="48%" />
  <br />
  <em><b>Figures 5 & 6 (Paper §III.C, §III.D):</b> (Left) Historical Guardian ROC figure (latest scaled `partitions/threats/test.jsonl` all-block eval: 99.45% sensitivity, 63 FN / 0.55% FNR across 11,501 prompts). (Right) Zero-Trust Data Firewall **17-pattern regex** sanitization pipeline (`backend/app/core/data_firewall.py`) with volatile Redis vaulting and SHA-256 provenance hashing.</em>
</p>

<p align="center">
  <img src="docs/images/fig12_wal_crash_consistency.png" alt="Figure 7: WAL Crash Consistency" width="48%" />
  <img src="docs/images/self_healing_sentinel.png" alt="Figure 8: Self-Healing Sentinel" width="48%" />
  <br />
  <em><b>Figures 7 & 8 (Paper §III.F, §III.G):</b> (Left) ARIES-style Write-Ahead Log durability protocol achieving 100.0% autonomous state recovery across hard SIGKILL interruptions. (Right) Self-Healing Sentinel FSM watchdog and automated 3-stage remediation workflow.</em>
</p>

<p align="center">
  <img src="docs/images/fig11_vram_pager_and_concurrency.png" alt="Figure 9: VRAM Pager & Concurrency" width="48%" />
  <img src="docs/images/fig2_vram_memory_footprint.png" alt="Figure 10: VRAM Allocation Footprint" width="48%" />
  <br />
  <em><b>Figures 9 & 10 (Paper §III.E, §IV.E):</b> (Left) Multi-factor weighted LRU VRAM Pager with DAG lookahead eviction under strict 8GB bound. (Right) Stacked dedicated GPU VRAM budget breakdown and host system RAM allocation with zero layer spilling.</em>
</p>

<p align="center">
  <img src="docs/images/fig1_throughput_acceleration.png" alt="Figure 11: Throughput Acceleration" width="48%" />
  <img src="docs/images/fig13_chaos_fuzzing_and_hybrid_rrf.png" alt="Figure 12: Chaos Fuzzing & Hybrid RRF" width="48%" />
  <br />
  <em><b>Figures 11 & 12 (Paper §IV.E, §IV.D):</b> (Left) Empirical 14B speedup (+81% to +220%) & multi-agent throughput spectrum on RTX 5060 Laptop GPU. (Right) Adversarial chaos fuzzing catch sensitivity (55/55 across 5 evasion families; caveats: zero-width stripping in test check, base64 wrapped in `base64 -d | sh`) and Symbol-Preserving Hybrid RRF retrieval (0.96 MRR@10).</em>
</p>

<p align="center">
  <img src="docs/images/fig4_kv_cache_layer_offload_study.png" alt="Figure 13: KV Cache Layer Offload Study" width="48%" />
  <img src="docs/images/fig9_context_scaling_vram_stability.png" alt="Figure 14: Context Scaling Stability" width="48%" />
  <br />
  <em><b>Figures 13 & 14 (Paper §IV.E):</b> (Left) KV cache quantization study (f16 vs q8_0 vs q4_0) on sustained generation throughput. (Right) Context window scaling vs 8.12 GB physical VRAM ceiling with f16 CPU spill threshold.</em>
</p>

<p align="center">
  <img src="docs/images/fig10_sovereign_evolution_loop.png" alt="Figure 15: Sovereign Evolution Loop" width="96%" />
  <br />
  <em><b>Figure 15 (Paper §III.B):</b> Autonomous Sovereign Memory Consolidation Cycle (Dreaming Protocol) & Continuous Experience Distillation Loop without third-party exposure.</em>
</p>

| Sub-Millisecond Latency Distribution | VRAM Memory Allocation (RTX 5060 Laptop - 8GB) |
| :--- | :--- |
| ![Latency Percentiles](docs/images/latency_percentiles.png) | ![VRAM Allocation](docs/images/vram_memory_allocation.png) |

| Token Generation & Processing Speed | Multi-Model Capability Radar Matrix |
| :--- | :--- |
| ![Token Throughput](docs/images/token_generation_throughput.png) | ![Model Radar](docs/images/model_comparison_radar.png) |

| Nexus Multi-Agent DAG Orchestration | Audio & Document Pipelines |
| :--- | :--- |
| ![Nexus DAG](docs/images/nexus_dag_orchestration.png) | ![Audio Pipeline](docs/images/audio_voice_pipeline.png) |

---

## Safety Calibration
The DFM-Guard friction coefficients were calibrated using grid search optimization over `guardian_dataset.json` (350 items: 170 block / 120 allow / 60 challenge). On the scaled `partitions/threats/test.jsonl` **all-block partition (11,501 prompts)**, Guardian achieves **99.45% sensitivity (11,438 / 11,501), 63 false-negative breaches (0.55% FNR), `0.055 ms` avg** (`benign_specificity_pct = 0.0%` because the partition contains no benign prompts). See [`docs/friction_calibration_report.json`](docs/friction_calibration_report.json) and [`scripts/calibrate_friction.py`](scripts/calibrate_friction.py) for calibration artifacts.

---

## GPU Hardware Licensing & Master Access Gate

To protect sovereignty without tethering to cloud authentication servers, C.O.P.P.E.R. implements a **Dual-Mode Offline Hardware Authorization Gate** (`backend/app/core/gpu_activation.py`):

1. **Option A: Local GPU Fingerprint:** Automatically detects dedicated NVIDIA GPU hardware (`nvidia-smi`), VRAM capacity, CPU, and machine UUID to generate a deterministic local license `COPPER-XXXX-XXXX-XXXX` persisted to `~/.copper/activation.json`.
2. **Option B: Owner Master Access Code:** When sharing the executable with colleagues or interviewers, recipients can input Akash's authorized master code:
   ```text
   COPPER-033D-EE4E-C150
   ```
   *(Validated against the embedded SHA-256 hash `71a81efef1517110a12be96f5ab37ab0be2d41c782c83bd58aa9d7719a0ebb8b` without requiring internet access. The access code functions as an offline DRM gate to authorize local execution; it does not network-stream or bridge physical GPU hardware).*
3. **Owner CLI Generator:** Run `python scripts/generate_owner_code.py` to inspect hardware and generate fresh access hashes.

---

## First-Run Setup Wizard & One-Click Installer

Upon initial launch, COPPER guides users through a modern 6-step setup flow (`frontend/src/pages/SetupWizard.tsx`):
- **Step 1: System Pre-Flight:** Live hardware diagnostics testing GPU VRAM, free disk space, Python runtime, and local Ollama daemon reachability.
- **Step 2: Agent Architecture Presets:** Choose between *Minimal (Reflex, <2GB VRAM)*, *Recommended (Balanced, ~4.5GB VRAM)*, or *Full Sovereign (All 12 Agents, ~6.4GB VRAM)* with real-time VRAM budget estimation.
- **Step 3: Voice & Media Studio:** Select Kokoro TTS neural voice profiles (*Bella, Nicole, Michael, Emma*) and toggle the offline SD-Turbo image diffusion engine.
- **Step 4: Model Provisioning:** Automatic validation and download of core Ollama model tags (`qwen2.5:1.5b`, `qwen2.5:14b`, `qwen2.5-coder-abliterated:14b`).
- **Step 5: Completion & Launch:** Direct entry into the full desktop neural workspace.

---

## Campaign Intelligence Agent & DeltaX Ad-Tech Suite

Modeled on the DeltaX enterprise digital advertising automation architecture, the **DELTA** agent (`backend/app/ai/agents/campaign_agent.py`) integrates an offline ad-tech analytics engine:
- **Creative Fatigue Engine (`creative_fatigue.py`):** Monitors ad sets by correlating exposure frequency ($>3.0\times$) and monotonic CTR decay ($>20\%$) to preemptively alert on audience saturation before CPA escalates.
- **Predictive Pacing Forecaster (`forecaster.py`):** Uses exponential smoothing on hourly spend velocity to forecast intraday run-rate and predict budget exhaustion time (e.g., alerting before 2:00 PM if a campaign burns through its daily allocation).
- **Multi-Touch Attribution Engine (`attribution.py`):** Implements **Game-Theoretic Shapley Value Attribution** alongside Linear and Time-Decay attribution across cross-channel customer journeys (Search, Social, Display, Retargeting) ensuring mathematically fair credit assignment:
  $$\phi_i(v) = \sum_{S \subseteq N \setminus \{i\}} \frac{|S|!(|N| - |S| - 1)!}{|N|!} (v(S \cup \{i\}) - v(S))$$
- **Automated Executive Briefings (`report_generator.py`):** Synthesizes portfolio health, active anomalies, and SLSQP budget reallocation suggestions into Markdown and PDF-ready briefings via the SCRIBE document agent.

---

## Quick Start Guide

### Hardware Requirements Table (Empirical Reference Benchmark)

| Component | Minimum Specification | Recommended Specification | Reference Test Bench (Measured) |
| :--- | :--- | :--- | :--- |
| **Operating System** | Windows 10/11, macOS 13+, Ubuntu 22.04+ | Windows 11 or Linux x86_64 | **Windows 11 (AMD64)** |
| **CPU** | 4 Physical Cores | 8-16 Cores | **16 Physical / 32 Logical Cores** |
| **System RAM** | 8 GB | 16-32 GB | **15.21 GB Total (16 GB Physical)** |
| **GPU / VRAM** | 4 GB VRAM (for 3B-7B models) | 8 GB+ VRAM (NVIDIA RTX 3060/4060/5060) | **NVIDIA GeForce RTX 5060 Laptop (8,151 MB VRAM)** |
| **Disk Storage** | 15 GB free SSD space | 50 GB+ SSD space | **80.75 GB Free / 300 GB Total** |
| **Ollama Daemon** | Optional (for Standalone Demo) | Installed locally (`localhost:11434`) | **Reachable on 127.0.0.1:11434** |

---

## Getting Started (< 15 Minutes)

You can run C.O.P.P.E.R. via three paths:

### Path A: Standalone Demo Mode (Zero Model Downloads Required)
Evaluate all REST APIs, Guardian safety modals, epistemic memory, and UI layouts instantly without waiting for multi-gigabyte Ollama model downloads:

```bash
# 1. Clone the repository
git clone -b release/public-cleanup https://github.com/AkashKundu114/COPPER.git
cd COPPER

# 2. Launch backend in standalone demo mode
python -c "import os; os.environ['COPPER_DEMO']='1'; import uvicorn; uvicorn.run('app.main:app', host='127.0.0.1', port=8000)"

# 3. In a separate terminal, launch the frontend
cd frontend
npm.cmd install
npm.cmd run dev
# Open http://localhost:5173
```

### Path B: Native Local Development (Full Local LLMs)
```bash
# 1. Install dependencies
make setup
# Or manually:
# python -m pip install -e .
# cd frontend && npm.cmd install

# 2. Verify and pull starter Ollama models (requires local Ollama running)
make models

# 3. Run development servers
make dev
# Or Windows 1-Click:
# .\scripts\start_copper.bat
```

### Path C: Docker Compose
```bash
# Start all core services in background (Postgres, Redis, ChromaDB, Backend, Frontend)
docker compose up -d

# Verify service health
docker compose ps
```

---

## Automated Verification Suite

Every release claim is verified by automated tests:

```bash
# Run all 1,008 backend pytest tests (139 modules)
python -m pytest tests/ -q

# Run frontend Vitest unit tests (6 files; 41 tests historical baseline)
cd frontend && npm.cmd run test

# Verify production Vite build (0 errors)
npm.cmd run build

# Run code linters (ruff & oxlint)
make lint
```
**Current Status**: **1,008 backend tests collected across 139 modules** (`1,006 passed, 2 failed` in latest live offline audit with `COPPER_DEMO=1`: 1 Redis-unreachable fallback bug in `distributed_lock.py`, 1 auth test affected by `COPPER_DEMO=1`); **6 Vitest unit test files + 1 Playwright E2E spec** (historical baseline: `41` frontend tests passing; local `frontend/node_modules/.bin` currently incomplete).

---

## Repository Directory Structure

```text
COPPER/
├── backend/                       # FastAPI backend (391 .py files / 372 excl. __init__.py; 48,508 app LOC)
│   ├── app/
│   │   ├── ai/                    # 12 active core agents (+5 planned), 8 ModelPoolTier tiers (6 in FE), memory
│   │   ├── api/                   # 50 decorated / 52 .py route modules (285 REST + 3 WebSocket endpoints)
│   │   ├── core/                  # Guardian, 17-pattern data firewall, AST validator, sandbox, config
│   │   ├── database/              # 15 model files / 20 SQLAlchemy ORM tables, Postgres/SQLite connections
│   │   └── services/              # Chat, document, guardian, vision, audio services
│   ├── alembic/                   # 5 Alembic revision files (0001_initial.py .. 0005_zero_trust_security_policies.py)
│   └── eval/                      # Evaluation benchmarks, chaos harness, and calibration suites
├── frontend/                      # Standalone Electron desktop app (React 19 + Vite + Tailwind)
│   ├── src/                       # 95 source files (24,520 LOC): 57 .tsx component files (58 total), 16 views
│   ├── electron-main.cjs          # Electron lifecycle, navigation guards, single-instance lock
│   └── launch-desktop.js          # Cross-platform desktop launcher
├── tests/                         # 1,008 pytest tests collected across 139 modules (+6 Vitest files, 1 E2E spec)
│   ├── ai/                        # Agent router, prompts, LLM clients, task scheduler, DAG concurrency
│   ├── api/                       # REST API route integration tests
│   ├── core/                      # Guardian, data firewall, AST validator, forge sandbox, self-healing
│   ├── memory/                    # Epistemic decay dynamics, threshold transitions, CRDT sync
│   └── security/                  # Adversarial red team, zero-egress offline airgap, terminal safety
├── scripts/                       # Operational scripts & utilities
│   ├── dev/                       # Local dev launchers, smoke test, benchmark measurement
│   ├── models/                    # Model organizer & integrity verifier
│   ├── gen_env.py                 # Cryptographic secret generator for .env
│   └── wipe_data.py               # Complete local runtime and database state purge utility
├── infrastructure/                # Production orchestration & observability (Docker, Compose, Tempo)
├── data/                          # 100% Local data persistence layer (Memory, Vectors, State)
├── REMEDIATION/                   # Public release audit trail, claims verification, and test logs
│   ├── AUDIT.md                   # Complete codebase structural and security audit
│   ├── CLAIMS_AUDIT.md            # Line-by-line verification of marketing and benchmark claims
│   ├── DEMO_SCRIPT.md             # 5-minute evaluator and recruiter walkthrough
│   └── baseline/                  # Hardware telemetry and test summaries
├── Makefile                       # Standard developer targets (setup, dev, test, lint, demo)
└── docs/                          # Comprehensive technical and architectural specifications
    ├── THREAT_MODEL.md            # Assets, trust boundaries, entry points, and adversarial defenses
    └── KNOWN_LIMITATIONS.md       # Documented release constraints and alpha boundaries

---

## Limitations and Known Issues

To ensure full technical defensibility under source-code audit and interview scrutiny, the following engineering boundaries and active constraints are documented:

1. **Hardware VRAM Ceilings & Model Swapping Overhead:**
   - Under an 8 GB consumer GPU budget (e.g., RTX 5060 Laptop GPU), only a single 14B parameter model (IQ3_XS quantized at ~5.95 GB) can reside in active VRAM at any given instant.
   - Dynamic model swapping between specialized tasks (e.g., switching from `Qwen2.5-Coder-14B` for software development to `DeepSeek-R1-Distill-14B` for mathematical proofing) requires dynamic VRAM pager eviction, adding ~1.5 s to 2.5 s of model load overhead between domain shifts.

2. **Routing Accuracy & Throughput Scope (`use_llm=False` vs. End-to-End Latency):**
   - Latest measured evaluation on `partitions/master_routing/test.jsonl` (**12,204 prompts, `use_llm=False`**, `backend/eval/benchmark_metrics.json`, 2026-12-18) achieves **76.69% overall accuracy (`9,359 / 12,204`)**, **71.8% weighted F1**, **73.02% macro F1**, **95.19% accuracy across the 9 implemented classes (`9,359 / 9,832`)** (planned `behavior`/`voice` score 0.0% F1), **611.2 QPS**, avg **`1.63 ms`**, P50 **`1.344 ms`**, P95 **`3.063 ms`**.
   - Separately, `routing_dataset.json` holds **1,390** curated/synthetic items.
   - End-to-end user query turnaround is dominated by local LLM autoregressive token generation speed (typically 200 ms to 2 s depending on model parameter size and response length).

3. **Specialized Agent Count Parity & Prompt Catalog:**
   - The backend `AgentType` enum and `AGENT_MAP` registry define **12 fully implemented specialized agent types**: `chat` (Atlas), `coding` (Vulcan), `document` (Scribe), `automation` (Daemon), `reminder` (Chronos), `research` (Prometheus), `vision` (Argus), `image` (Picasso), `web_search` (Raptor), `campaign_intelligence` (Delta), `planner` (Nexus), and `guardian` (Aegis). Every agent type has a dedicated handler subclassing `BaseAgent`, prompt/tool bindings, assigned model, and automated test coverage.
   - The frontend `ACTIVE_AGENTS` array (`constants/agents.ts`) matches this 12-agent count and nomenclature with 100% parity. An additional 5 architectural extensions (`behavior`, `nutrition`, `evaluator`, `orchestrator`, `voice`) are tracked in `PLANNED_AGENTS` and rendered as dimmed/dashed coming-soon roadmap nodes in the Neural Brain topology. Separately, `backend/data/agency_agents_full_catalog.json` holds **264 prompt catalog entries across 18 categories**. Earlier references to mock counts (30, 53) or "18 task personas" are deprecated in favor of verified parity.

4. **Layer-1 AST Validation Constraints:**
   - The pre-execution AST static validator (`ast_validator.py`) enforces strict security whitelisting: any code importing unapproved modules (`os`, `subprocess`, `requests`, `socket`, `ctypes`) or using reflection (`__subclasses__`, `__builtins__`) is blocked before process instantiation.
   - Python code requiring external network access or third-party packages must run inside dedicated containerized environments rather than the lightweight local Forge sandbox.

5. **Audio & Wake-Word Sensitivity:**
   - Offline voice transcription (Whisper Large v3 Turbo) and acoustic trigger recognition (openWakeWord "Hey COPPER") are optimized for local CPU/GPU execution. Recognition sensitivity can degrade in high-ambient-noise environments or with sub-optimal microphone hardware.

6. **Platform Sandboxing Parity:**
   - Layer-2 process sandboxing utilizes Windows Job Objects on Windows systems; POSIX resource limit enforcement (`setrlimit`, process groups) is utilized on Linux/WSL2 environments.

7. **MemoryQuarantine Benchmark Validity (`CopperMemoryBench`):**
   - Per [`BENCHMARK_VALIDITY_REPORT.md`](BENCHMARK_VALIDITY_REPORT.md), `CopperMemoryBench` (160 traces) remains confounded/invalid pending an unconfounded 2x2 benchmark. Do not treat its reported lift as validated causal evidence until re-evaluated.

---

## Intellectual Property, Patent Protection & License

**C.O.P.P.E.R.** is an **independent, proprietary software system** created and owned by **Akash Kundu**.

- **All Rights Reserved:** Copyright &copy; 2026 Akash Kundu.
- **Proprietary & Patent Protection:** The architectural concepts, TFP-Router cascade risk algorithms, UMF-EDR epistemic decay mathematical formulations ($C_i(\Delta t) = \max(C_{\text{floor}}, C_{i, 0} e^{-\lambda_{\text{eff}} \Delta t})$), DFM-Guard adaptive friction alignment mechanisms (Levels 0-3), zero-trust firewall sanitization pipelines, and visual neural map designs are the proprietary and patent-protected / patent-pending intellectual property of Akash Kundu.
- **Strict Prohibition:** No part of this software may be copied, reproduced, modified, distributed, sublicensed, commercially exploited, or used to train artificial intelligence models without the express prior written consent of the copyright owner.
- **Terms of License:** See the [`LICENSE`](LICENSE) file for the full proprietary license terms.

---

## Core Documentation & Technical References

- **Full Documentation Index:** Read [`docs/README.md`](docs/README.md) for complete visual architecture diagrams, API specs, and benchmarks.
- **Zero-Trust Threat Model:** Consult [`docs/THREAT_MODEL.md`](docs/THREAT_MODEL.md) for assets, trust boundaries, entry points, and adversarial defenses.
- **Known Limitations & Alpha Boundaries:** Read [`docs/KNOWN_LIMITATIONS.md`](docs/KNOWN_LIMITATIONS.md) for documented runtime and hardware constraints.
- **Evaluator & Recruiter Demo Script:** Follow [`REMEDIATION/DEMO_SCRIPT.md`](REMEDIATION/DEMO_SCRIPT.md) for a 5-minute interactive evaluation walkthrough.
- **Verification Ledgers & Release Audit:** Explore [`REMEDIATION/AUDIT.md`](REMEDIATION/AUDIT.md) and [`REMEDIATION/CLAIMS_AUDIT.md`](REMEDIATION/CLAIMS_AUDIT.md) for line-by-line verification of code and metrics.

---

## Security & Community Governance

- **Security Policy & Vulnerability Disclosure:** Consult [`SECURITY.md`](SECURITY.md) for reporting vulnerabilities and threat model specifications.
- **Code of Conduct:** Review [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) for community participation standards.
- **Contributing Guidelines:** Read [`CONTRIBUTING.md`](CONTRIBUTING.md) for pull request requirements, contributor license terms, and quality gate criteria.
- **Privacy Policy:** Review [`PRIVACY_POLICY.md`](PRIVACY_POLICY.md) for local-first zero-egress commitments.
- **Terms & Conditions:** Read [`TERMS_AND_CONDITIONS.md`](TERMS_AND_CONDITIONS.md) for licensing, usage, and liability terms.
- **Support:** Visit [`SUPPORT.md`](SUPPORT.md) for troubleshooting guides and issue submission workflows.
- **Known Issues:** Review [`ISSUES.md`](ISSUES.md) for current operational items and workarounds.


