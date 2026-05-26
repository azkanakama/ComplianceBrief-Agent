# Application Description — ComplianceBrief Agent

## Project Summary

ComplianceBrief Agent is a MiMo-powered terminal-first multi-agent compliance and policy analysis system that converts long policies, SOPs, audit notes, and control documents into compliance checklists, gap analysis, and risk memos.

## Problem

Teams struggle to translate long policies and audit documents into actionable controls, ownership, evidence requirements, and risk findings. ComplianceBrief Agent turns policy documents into structured compliance briefs.

## Solution

A terminal-first multi-agent pipeline. The system ingests compliance signals, routes them through specialized agents, tracks token usage per stage, and emits structured reports. The pipeline is deterministic in mock mode, which makes the demo reproducible without any external dependency.

## Multi-Agent Workflow

- Policy Loader Agent: Loads policy and SOP documents from corpus.
- Control Mapper Agent: Maps policy clauses to control families.
- Requirement Extractor Agent: Extracts atomic requirements with verbs and owners.
- Gap Analyzer Agent: Identifies control gaps against current evidence.
- Evidence Checklist Agent: Builds an evidence checklist per requirement.
- Risk Memo Agent: Drafts a risk memo with severity and mitigation.
- Compliance Report Agent: Assembles the audit-readiness report.

## MiMo Relevance

The pipeline is designed for the MiMo V2.5 / V2.5 Pro pair:

- **MiMo V2.5** — high-throughput extraction and structural classification stages.
- **MiMo V2.5 Pro** — long-context synthesis, judgment, and final summary stages.

A Token Usage Tracker provides per-agent cost visibility, which is necessary for production-scale operation.

## Expected Usage

- Daily: 35,000,000 tokens.
- Monthly: 1,050,000,000 tokens.
- Enterprise-Compliance scale: 4,000,000,000+ tokens per month.

## Proof Materials

Five recommended captures:

1. GitHub repo root.
2. Terminal `python3 main.py` output.
3. Token usage table.
4. A generated sample report.
5. `secret_scan.sh` passing.
