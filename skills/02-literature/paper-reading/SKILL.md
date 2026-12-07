---
name: paper-reading
description: Critically dissect a single paper with page-anchored evidence notes. Triggers on "critical paper reading", "论文精读".
---

# Paper Reading

## When to use

- Read and critically evaluate a single paper, extracting claims, method details, assumptions, evidence and reproduction risks.

**Not for:** `literature-search` for finding papers; `literature-synthesis` for comparing multiple papers; `peer-review` for reviewing your own draft.

## Steps

1. Inspect the primary document directly; record exact bibliographic metadata, venue, year and code/data availability.
2. Summarize the core problem, claimed contribution, key method/equations and experimental setup with section or page anchors.
3. Audit evidence strength: check baselines, metrics, statistical validity, ablation coverage and whether conclusions overreach the data.
4. Note concrete limitations, unstated assumptions, reproduction blockers and actionable takeaways for the researcher's own study.

**Output:** Suggested path, subject to [human audit](../../../references/human-audit.md): `docs/literature/notes/<citekey>.md`.

## Verify

- Claims and numbers trace to explicit sections, tables or figures in the source paper; uninspected appendices or paywalled items are marked unavailable.

## References

- [research-principles.md](../../../references/research-principles.md) — shared purity, evidence and audit rules.
- [evidence-standards.md](../../../references/evidence-standards.md) — attribution and primary-source verification.
- [human-audit.md](../../../references/human-audit.md) — document consent and review standards.
