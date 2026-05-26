# Token Consumption — ComplianceBrief Agent

## Per-Agent Table

| Agent | Stage type | Token footprint |
|-------|-----------|-----------------|
| Policy Loader Agent | extraction or judgment | small to large |
| Control Mapper Agent | extraction or judgment | small to large |
| Requirement Extractor Agent | extraction or judgment | small to large |
| Gap Analyzer Agent | extraction or judgment | small to large |
| Evidence Checklist Agent | extraction or judgment | small to large |
| Risk Memo Agent | extraction or judgment | small to large |
| Compliance Report Agent | extraction or judgment | small to large |

## Daily Usage

Estimated daily run volume: **35,000,000 tokens**.

## Monthly Usage

Steady-state monthly volume: **1,050,000,000 tokens**.

## Scale Usage

Enterprise-Compliance scale projected monthly volume: **4,000,000,000+ tokens**.

## Why Max-Tier Helps

The long-context synthesis and judgment agents in this pipeline are MiMo V2.5 Pro candidates. A standard allocation is comfortable for the public demo, but enterprise compliance-scale rollout pushes the long-context stages well beyond a non-Max tier in steady state.

## Why Standard Allocation May Be Insufficient

- Long, multi-source inputs at the Pro stages.
- Frequent reruns for QA and human-in-the-loop review.
- Burst patterns at month-end / incident windows.
