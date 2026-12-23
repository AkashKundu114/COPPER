# C.O.P.P.E.R. Documentation Hub

Welcome to the official technical documentation and architectural reference for **C.O.P.P.E.R.** (Centralized Omnifunctional Personal Productivity and Execution Routine).

---

## Visual Architecture & Benchmark Gallery

All empirical benchmarks, cognitive architectures, and security pipelines below detail the system mechanics and profiling results:

| Core Architecture & Mechanics Figures | Empirical Hardware Telemetry & Pipelines |
| :--- | :--- |
| **Fig. 1:** System Architecture Topology<br>![System Architecture Topology](images/fig8_system_architecture_topology.png) | **Hardware Telemetry:** Sub-Millisecond Latency Percentiles<br>![Latency Percentiles](images/latency_percentiles.png) |
| **Fig. 2:** Multi-Agent Routing Confidence Matrix<br>![Multi-Agent Routing Matrix](images/fig5_multi_agent_routing_matrix.png) | **Hardware Telemetry:** VRAM Memory Allocation Profile<br>![VRAM Allocation](images/vram_memory_allocation.png) |
| **Fig. 3:** Routing Latency vs. Throughput Pareto Curve<br>![Latency Throughput Pareto](images/fig3_latency_throughput_pareto.png) | **Hardware Telemetry:** Token Generation Throughput<br>![Token Throughput](images/token_generation_throughput.png) |
| **Fig. 4:** Epistemic Memory Decay & Reinforcement<br>![Epistemic Memory Decay Dynamics](images/fig6_epistemic_memory_decay_dynamics.png) | **Model Comparison:** 15-Fleet Capability Radar<br>![Model Comparison Radar](images/model_comparison_radar.png) |
| **Fig. 5:** Guardian Firewall Safety ROC Curve<br>![Guardian & Firewall Safety ROC](images/fig7_guardian_firewall_safety_roc.png) | **Guardian Protocol:** 4-Tier Autonomy-Friction Continuum<br>![Guardian Protocol](images/guardian_intervention_levels.png) |
| **Fig. 6:** Zero-Trust Data Firewall Verification Pipeline<br>![Data Firewall](images/data_firewall_pipeline.png) | **Epistemic Engine:** Classification Hierarchy Layers<br>![Epistemic Memory](images/epistemic_memory_layers.png) |
| **Fig. 7:** Write-Ahead Log (WAL) Crash Durability<br>![WAL Crash Consistency](images/fig12_wal_crash_consistency.png) | **Nexus Engine:** Multi-Agent DAG Task Decomposition<br>![Nexus DAG Orchestration](images/nexus_dag_orchestration.png) |
| **Fig. 8:** Autonomous Self-Healing Sentinel Watchdog<br>![Self-Healing Sentinel](images/self_healing_sentinel.png) | **Voice Pipeline:** Wake-Word & Tiered Voice Activation<br>![Voice Activation Pipeline](images/audio_voice_pipeline.png) |
| **Fig. 9:** VRAM Weighted LRU Pager & Concurrency<br>![VRAM Pager & Concurrency](images/fig11_vram_pager_and_concurrency.png) | **Document Engine:** Executive Report Generation<br>![Document Pipeline](images/document_generation_pipeline.png) |
| **Fig. 10:** Physical GPU VRAM Budget Allocation<br>![VRAM Memory Footprint](images/fig2_vram_memory_footprint.png) | **System Footprint:** Host RAM Consumption Profile<br>![System RAM Footprint](images/system_ram_footprint.png) |
| **Fig. 11:** Quantized Model Throughput Acceleration<br>![Throughput Acceleration](images/fig1_throughput_acceleration.png) | **Routing Benchmark:** Sub-Millisecond Classification<br>![Routing Accuracy](images/routing_accuracy_benchmark.png) |
| **Fig. 12:** Adversarial Chaos Fuzzing & Hybrid RRF<br>![Chaos Fuzzing & Hybrid RRF](images/fig13_chaos_fuzzing_and_hybrid_rrf.png) | |
| **Fig. 13:** KV Cache Layer Offload & Quantization<br>![KV Cache Layer Offload Study](images/fig4_kv_cache_layer_offload_study.png) | |
| **Fig. 14:** Context Window Scaling Stability<br>![Context Scaling & VRAM Stability](images/fig9_context_scaling_vram_stability.png) | |
| **Fig. 15:** Sovereign Memory Consolidation Cycle<br>![Sovereign Evolution Loop](images/fig10_sovereign_evolution_loop.png) | |

---

## Documentation Structure

```
docs/
├── benchmarks.md                     # Full hardware profiling & multi-model evaluation report
├── architecture/                     # Architecture & System Design
│   ├── overview.md                   # High-level architecture, sub-systems & tech stack
│   ├── schema.md                     # Relational, vector, & state schemas
│   ├── security.md                   # Zero-trust privacy, PII scanner, & firewall rules
│   └── voice-activation.md           # Wake-word voice activation & tiered inference spec
├── technical/                        # Technical Requirements & Engineering Guides
│   ├── trd.md                        # Technical Requirements Document & APIs
│   ├── implementation.md             # Developer codebase layout & agent creation guide
│   └── model-selection.md            # Local model catalog & quantization strategy
├── research/                         # [Offline/Embargoed] Academic research manuscripts & paper drafts
│   └── (Maintained in root /research during paper submission)
├── setup/                            # Installation & Operational Guides
│   ├── development.md                # Local environment, Docker, & desktop build setup
│   ├── deployment.md                 # Docker Compose production & K8s deployment
│   ├── models.md                     # Local model downloads & hardware guide
│   └── troubleshooting.md            # Operational diagnostics & common FAQs
├── planning/                         # Roadmap & Open Architectural Decisions
│   ├── roadmap.md                    # Product roadmap & milestone timeline
│   └── open-questions.md             # Architectural trade-offs & open questions
├── ui_ux/                            # User Interface & Experience Design
│   ├── design-brief.md               # UI/UX design brief & desktop OS spec
│   ├── interface-spec.md             # Live desktop app & neural UI spec
│   └── accessibility.md              # Accessibility (a11y) standards & design tokens
├── diagrams/                         # Visual Architecture & Sequence Flow Diagrams
│   ├── system-architecture.md        # Mermaid system architecture diagrams
│   ├── app-flow.md                   # Request lifecycle & memory flow sequence diagrams
│   └── state-machines.md             # Agent registry, memory, & guardian state machines
└── images/                           # High-Resolution (300+ DPI) Performance & Architecture Charts
```

---

## Release Milestones & Repository Tags

C.O.P.P.E.R. releases are aligned across git tags, packages, and verification gates:

| Repository Tag | Focus | Verification Status |
| :--- | :--- | :--- |
| **`v0.1.0-alpha`** | **Active Alpha Baseline**: Public-release cleanup, zero-egress network isolation, 12 active core agents (+ 5 planned), 8 `ModelPoolTier` tiers (6 in frontend), **5 Alembic revision files** / **20 SQLAlchemy ORM tables** (15 model files), terminal safety corpus (29 vectors). | **1,008 backend tests collected** (1,006 pass / 2 fail offline w/ `COPPER_DEMO=1`); 6 Vitest files + 1 Playwright E2E spec (41 FE baseline) |
| **`v3.0.0`** | **Forge UI Redesign & Chaos Resilience**: Forge warm-noir design system (`#D4845A`), Inter Variable and Geist Mono typography, 16+ views, chaos engineering harness (55/55 intercepted), CRC32 WAL recovery. | **614 tests passing** |
| **`v2.1.0`** | **GPU Licensing & Ad-Tech**: Local GPU fingerprint detection, owner master access code, 6-step setup wizard, DeltaX campaign intelligence. | **512 tests passing** |
| **`v2.0.0`** | **Next-Gen AI OS**: 25 ambient, predictive, delegation, and companion features, acoustic wake-word detection, causal state tracking, docx generator. | **508 tests passing** |
| **`v1.0.0`** | **Consolidated Multi-Agent Architecture**: Agent orchestration layer, Guardian alignment framework (Levels 0-3), zero-trust PII firewall, epistemic memory. | **480 tests passing** |

### Active Roadmap and Unreleased Capabilities
- **Unified Execution Control Plane (`backend/app/core/control_plane.py`):** Standardized 15-step execution lifecycle coordinating authorization, sensitivity, Guardian policies, and resource allocation.
- **Peer-to-Peer Epistemic Sync (`backend/app/ai/memory/epistemic_p2p_sync.py`):** End-to-end encrypted CRDT delta sync using AES-256-GCM and HMAC-SHA256 signatures.
- **Custom LoRA Presets (`scripts/train_qlora.py`):** Unsloth training scripts for Llama 3.1 and Qwen 2.5 Coder under strict 8.0 GB VRAM budgets.
- **WebSocket Operator Approval Channel (`backend/app/core/safety/operator_approval_manager.py`):** Real-time human-in-the-loop approval tickets for sensitive or high-friction operations.
- **MemoryQuarantine IEEE Publication:** Submission package for IEEE ICCECE 2027 including empirical proofs and figure assets. *Validity Notice:* Per [`../BENCHMARK_VALIDITY_REPORT.md`](../BENCHMARK_VALIDITY_REPORT.md), `CopperMemoryBench` (160 traces) remains confounded/invalid pending an unconfounded 2x2 benchmark.

---

## Key Document Links

- **[Comprehensive Benchmark & Multi-Model Report](benchmarks.md)**
- **[Architecture Overview](architecture/overview.md)**
- **[Backend Schema Specification](architecture/schema.md)**
- **[Data Firewall & Security](architecture/security.md)**
- **[Voice Activation & Tiered Inference](architecture/voice-activation.md)**
- **[Model Selection Strategy](technical/model-selection.md)**
- **[Implementation Guide](technical/implementation.md)**
- **[System Architecture](diagrams/system-architecture.md)**
- **[Request Lifecycle & App Flow](diagrams/app-flow.md)**
- **[State Machines Specification](diagrams/state-machines.md)**
- **[Zero-Trust Threat Model](THREAT_MODEL.md)**
- **[REST API Specification](API.md)**
- **[Epistemic Memory Dynamics](MEMORY.md)**
- **[Guardian Safety & Friction Engine](GUARDIAN.md)**
- **[Multi-Agent Registry & Model Pools](AGENTS.md)**
- **[Frequently Asked Questions (FAQ)](FAQ.md)**
- **[Known Limitations & Release Constraints](KNOWN_LIMITATIONS.md)**
- **[Development Setup Guide](setup/development.md)**
- **[Troubleshooting Guide](setup/troubleshooting.md)**
