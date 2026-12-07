---
name: data-analysis
description: Run reproducible statistical analysis and data checks with clean scripts. Triggers on "statistical analysis", "科研数据分析".
---

# Data Analysis

## When to use

- Explore datasets, run statistical tests, compute effect sizes/intervals and produce reproducible analysis summaries from raw data.

**Not for:** `scientific-plotting` for publication figure styling; `experiment-design` for pre-data protocol planning.

## Steps

1. Inspect raw data schema, sample sizes, units, missingness and outliers without mutating source files; confirm cleaning and exclusion rules.
2. Write clean, deterministic scripts (fixed seeds, explicit versions, relative paths) that separate preprocessing from statistical inference.
3. Verify test assumptions (normality, variance, independence) and report effect sizes, uncertainty intervals and exact p-values alongside primary metrics.
4. Separate pre-specified confirmatory analyses from exploratory findings; export machine-readable summary tables for downstream figures and prose.

**Output:** Suggested paths, subject to [human audit](../../../references/human-audit.md): `analysis/` scripts and `docs/results/analysis-summary.md`.

## Verify

- Analysis scripts run cleanly end-to-end on raw inputs; every reported statistic matches script output and preserves raw data untouched.

## References

- [research-principles.md](../../../references/research-principles.md) — shared purity, evidence and audit rules.
- [evidence-standards.md](../../../references/evidence-standards.md) — statistical reporting and data provenance.
- [human-audit.md](../../../references/human-audit.md) — document consent and review standards.
