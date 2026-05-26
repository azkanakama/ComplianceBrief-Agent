"""ComplianceBrief Agent — terminal demo entrypoint."""
from __future__ import annotations
import sys, pathlib
from config import load_config
from token_tracker import TokenLedger
from orchestrator import run_pipeline


BANNER = r"""
=====================================================
 ComplianceBrief Agent  -  policy and audit intelligence
=====================================================
"""


def main() -> int:
    cfg = load_config()
    print(BANNER)
    print(f"Mock Mode: {'ON' if not cfg.has_real_credentials else 'OFF'}  (no real API key required)")
    print(f"Model     : {cfg.model}")
    print(f"Pro Model : {cfg.pro_model}")
    print()

    ledger = TokenLedger()
    result = run_pipeline(cfg, ledger)

    print(f"Requirements extracted : {len(result['requirements'])}")
    for r in result['requirements']:
        print(f"  - {r}")
    print(f"Controls mapped        : {len(result['controls'])}")
    for c in result['controls']:
        print(f"  - {c}")
    print(f"Gaps found             : {len(result['gaps'])}")
    for g in result['gaps']:
        print(f"  - {g}")
    print(f"Evidence checklist     : {len(result['evidence'])} item(s)")
    for e in result['evidence']:
        print(f"  - {e}")
    print(f"Risk level             : {result['risk_level']}")
    print(f"Audit-readiness score  : {result['readiness_score']} / 100")
    print()

    print("---- Token usage ----")
    print(ledger.render_table())
    print()

    out_dir = pathlib.Path("reports"); out_dir.mkdir(exist_ok=True)
    out_path = out_dir / "generated_compliance_brief.md"
    out_path.write_text(result['report_md'], encoding="utf-8")
    print(f"Report saved: {out_path}")

    print()
    print("Safety: mock data only. Output is research support, not legal advice.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
