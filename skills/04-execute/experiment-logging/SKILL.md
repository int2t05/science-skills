---
name: experiment-logging
description: Record reproducible experiment runs, parameters, and failure analyses. Triggers on "experiment log", "实验记录", "失败归因".
---

# Experiment Logging

## When to use

- Maintain structured run records, track parameter changes, diagnose failed runs and preserve negative results with full provenance.

**Not for:** `data-analysis` for statistical inference; `research-handoff` for full session or project transfer.

## Steps

1. Capture exact run metadata: run ID, date, code commit/version, dataset version, hardware/environment, command line, hyperparameters and random seed.
2. Record observed quantitative outcomes, artifacts paths and anomalies immediately after execution without editing away failed or null runs.
3. For unexpected or failed runs, separate observed symptoms from root-cause hypotheses and log the exact diagnostic check that confirmed or refuted them.
4. Summarize what changed between consecutive runs and the concrete decision for the next iteration.

**Output:** Suggested path, subject to [human audit](../../../references/human-audit.md): `docs/experiments/run-log.md`.

## Verify

- Every logged run can be traced to its exact code/data/config state; failed and null results remain visible alongside successes.

## References

- [research-principles.md](../../../references/research-principles.md) — shared purity, evidence and audit rules.
- [evidence-standards.md](../../../references/evidence-standards.md) — provenance and negative-result retention.
- [human-audit.md](../../../references/human-audit.md) — document consent and review standards.
