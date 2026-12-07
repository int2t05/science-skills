---
name: research-handoff
description: Package current study state, artifacts, and open risks for handoff. Triggers on "research handoff", "研究交接".
disable-model-invocation: true
---

# Research Handoff

## When to use

- Summarize current research progress, verified results, active code/data locations, failed paths and immediate next decisions for another session or collaborator.

**Not for:** `experiment-logging` for single-run logs; `reproducibility-check` for full pre-submission verification.

## Steps

1. Record the current research question, active hypotheses and exact status of each workstream (`Confirmed`, `In Progress`, `Blocked`, `Abandoned`).
2. List authoritative paths for raw data, analysis scripts, latest experiment runs, manuscript drafts and environment specs.
3. Document dead ends, failed approaches and open methodological or writing decisions so the next session does not repeat resolved mistakes.
4. End with 1–3 concrete, prioritized next actions and the exact verification check needed to close each.

**Output:** Suggested path, subject to [human audit](../../../references/human-audit.md): `docs/research/handoff.md`.

## Verify

- Every referenced path, run ID and status reflects current repository state; verified facts and unresolved questions are cleanly separated.

## References

- [research-principles.md](../../../references/research-principles.md) — shared purity, evidence and audit rules.
- [human-audit.md](../../../references/human-audit.md) — document consent and approval states.
