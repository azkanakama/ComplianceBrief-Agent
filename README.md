# ComplianceBrief Agent

[![Status](https://img.shields.io/badge/status-public%20demo-blue)](.)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](.)
[![Mode](https://img.shields.io/badge/mode-mock--first-orange)](docs/mimo_integration.md)

> MiMo-powered terminal-first multi-agent compliance and policy analysis.

## Core Problem

Teams struggle to translate long policies and audit documents into actionable controls, ownership, evidence requirements, and risk findings. ComplianceBrief Agent turns policy documents into structured compliance briefs.

## Why MiMo

ComplianceBrief Agent is built around the MiMo V2.5 / V2.5 Pro family. The pipeline routes long-context tasks (multi-source synthesis, planning, judgment) to MiMo V2.5 Pro, and high-frequency structural extraction to MiMo V2.5. The terminal-first design keeps every agent inspectable: every step is observable in the console and on disk before any production wiring.

## Multi-Agent Pipeline

1. **Policy Loader Agent** — Loads policy and SOP documents from corpus.
2. **Control Mapper Agent** — Maps policy clauses to control families.
3. **Requirement Extractor Agent** — Extracts atomic requirements with verbs and owners.
4. **Gap Analyzer Agent** — Identifies control gaps against current evidence.
5. **Evidence Checklist Agent** — Builds an evidence checklist per requirement.
6. **Risk Memo Agent** — Drafts a risk memo with severity and mitigation.
7. **Compliance Report Agent** — Assembles the audit-readiness report.

A `Token Usage Tracker` records prompt and completion tokens per agent and prints a per-run ledger.

## Terminal Demo

```bash
python3 main.py
```

The demo runs in mock mode by default — no real API key required. Output is shaped for clear screenshot proof: project header, per-agent step, domain-specific findings, final summary, report path, token usage, and a safety note.

## Token Consumption Model

| Scope | Tokens |
|------|-------:|
| Daily | 35,000,000 |
| Monthly | 1,050,000,000 |
| Enterprise-Compliance scale | 4,000,000,000+ |

See [`docs/token_consumption.md`](docs/token_consumption.md) for the per-agent breakdown and why standard allocations may be insufficient at scale.

## Sample Reports

- `reports/sample_compliance_checklist.md`
- `reports/sample_control_mapping_report.md`
- `reports/sample_gap_analysis.md`
- `reports/sample_risk_memo.md`
- `reports/sample_audit_readiness_report.md`

## Sample Data

- `data/sample_policy.md`
- `data/sample_sop.md`
- `data/sample_audit_notes.md`
- `data/sample_controls.json`

## Safety

- No credentials are required to run the public demo.
- No `.env` files are committed.
- No destructive autonomous actions are taken.
- Output is research support and assistant-grade analysis, not professional, legal, or financial advice.
- All demo data is mock data.

See [`docs/safety.md`](docs/safety.md).

## Quick Start

```bash
git clone https://github.com/azkanakama/ComplianceBrief-Agent.git
cd ComplianceBrief-Agent
cp .env.example .env   # leave MIMO_API_KEY blank to keep mock mode
python3 main.py
bash scripts/secret_scan.sh
```

## Proof Materials

Recommended captures for submission:

1. GitHub repo root.
2. `python3 main.py` terminal output.
3. Token usage block / `docs/token_consumption.md`.
4. A generated sample report from `reports/`.
5. `bash scripts/secret_scan.sh` passing.

## Roadmap

- **Phase 1** — Terminal demo and sample reports (this repo).
- **Phase 2** — Real MiMo API integration.
- **Phase 3** — Workspace and team usage.
- **Phase 4** — Scale and plugin ecosystem.

See [`docs/roadmap.md`](docs/roadmap.md).

## License

MIT — see [LICENSE](LICENSE).
