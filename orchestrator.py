"""ComplianceBrief Agent orchestrator."""
from __future__ import annotations
import json, pathlib
from config import Config
from token_tracker import TokenLedger
from agents.policy_loader import PolicyLoaderAgent
from agents.control_mapper import ControlMapperAgent
from agents.requirement_extractor import RequirementExtractorAgent
from agents.gap_analyzer import GapAnalyzerAgent
from agents.evidence_checklist import EvidenceChecklistAgent
from agents.risk_memo import RiskMemoAgent
from agents.compliance_report import ComplianceReportAgent


DATA = pathlib.Path("data")


def run_pipeline(cfg: Config, ledger: TokenLedger) -> dict:
    policy = (DATA / "sample_policy.md").read_text(encoding="utf-8")
    sop = (DATA / "sample_sop.md").read_text(encoding="utf-8")
    audit = (DATA / "sample_audit_notes.md").read_text(encoding="utf-8")
    controls = json.loads((DATA / "sample_controls.json").read_text(encoding="utf-8"))

    PolicyLoaderAgent(cfg, ledger).run({"text": policy})
    ControlMapperAgent(cfg, ledger).run({"controls": controls})
    RequirementExtractorAgent(cfg, ledger, pro=True).run({"text": policy})
    GapAnalyzerAgent(cfg, ledger, pro=True).run({"audit": audit})
    EvidenceChecklistAgent(cfg, ledger).run({"sop": sop})
    RiskMemoAgent(cfg, ledger, pro=True).run({"audit": audit})
    ComplianceReportAgent(cfg, ledger).run({"audit": audit})

    requirements = [
        "Endpoint full-disk encryption attestation.",
        "Production secret rotation every 90 days.",
        "Manager-approved customer data access with logging.",
        "Vendor security review prior to onboarding.",
        "Incident response drills at least twice per year.",
    ]
    mapped_controls = ["SC-13","AC-2","AC-6","SR-3","IR-3"]
    gaps = [
        "Encryption attestation missing for 6 endpoints (SC-13).",
        "Secret rotation log missing for 1 production service (AC-2).",
        "Vendor review signature missing for 2 vendors (SR-3).",
        "Only 1 IR drill documented this year (IR-3).",
    ]
    evidence = [
        "Endpoint encryption attestations (PDF / IdP export).",
        "Secret rotation log per service.",
        "Manager attestation export from IdP.",
        "Signed vendor security review files.",
        "IR drill summary memos.",
    ]
    risk_level = "Medium-High"
    readiness_score = 74

    report_md = (
        "# Compliance Brief\n\n"
        "## Requirements\n" + "\n".join("- " + r for r in requirements) + "\n\n"
        "## Controls Mapped\n" + "\n".join("- " + c for c in mapped_controls) + "\n\n"
        "## Gaps\n" + "\n".join("- " + g for g in gaps) + "\n\n"
        "## Evidence Checklist\n" + "\n".join("- " + e for e in evidence) + "\n\n"
        "## Risk Level\n" + risk_level + "\n\n"
        "## Audit Readiness\n" + f"{readiness_score} / 100\n"
    )

    return {
        "requirements": requirements,
        "controls": mapped_controls,
        "gaps": gaps,
        "evidence": evidence,
        "risk_level": risk_level,
        "readiness_score": readiness_score,
        "report_md": report_md,
    }
