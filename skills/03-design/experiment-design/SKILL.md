---
name: experiment-design
description: Design controlled experiments, ablations, and statistical test plans. Triggers on "experiment design", "实验设计", "消融实验".
---

# Experiment Design

## When to use

- Design controlled experiments, ablation studies, baselines, sample-size plans and evaluation protocols to test stated hypotheses.

**Not for:** `hypothesis-framing` for forming claims; `methodology-audit` for auditing an existing protocol; `data-analysis` for analyzing collected outputs.

## Steps

1. Link each experimental condition (`E1`, `E2`, ...) directly to a hypothesis (`H1..Hn`) and define primary and secondary outcome metrics.
2. Specify fair baselines, positive/negative controls, ablation factors and randomization or data-splitting rules that prevent leakage.
3. Pre-specify sample sizes or compute budgets, number of seeds/replicates, statistical tests and multiple-comparison corrections.
4. Define decision criteria in advance: what outcome supports, refutes or leaves the hypothesis inconclusive, plus failure fallbacks.

**Output:** Suggested path, subject to [human audit](../../../references/human-audit.md): `docs/experiments/protocol.md`.

## Verify

- Every hypothesis maps to at least one controlled test; baselines, splits, seeds, metrics and statistical tests are specified before execution.

## References

- [research-principles.md](../../../references/research-principles.md) — shared purity, evidence and audit rules.
- [evidence-standards.md](../../../references/evidence-standards.md) — statistical reporting and reproducibility standards.
- [human-audit.md](../../../references/human-audit.md) — document consent and review standards.
