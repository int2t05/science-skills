---
name: manuscript-drafting
description: Draft evidence-locked academic sections grounded in real data and sources. Triggers on "draft manuscript", "撰写论文正文".
---

# Manuscript Drafting

## When to use

- Draft new manuscript sections (Abstract, Introduction, Method, Results, Discussion, Limitations) strictly grounded in verified experiments and literature.

**Not for:** `paper-outline` for initial structure; `academic-polishing` for revising existing prose; `latex-workflow` for build/formatting fixes.

## Steps

1. Load the approved outline, raw result tables, figure captions and verified citation keys before writing; never invent numbers or references.
2. Draft section by section using precise, claim-calibrated language (distinguish causal evidence, correlation and hypothesis).
3. Keep notation, units, sample sizes and terminology consistent across text, equations, tables and figures; insert `[TBD: <evidence needed>]` where facts are missing.
4. Include an honest Limitations section naming scope boundaries, assumptions and negative results.

**Output:** Suggested path, subject to [human audit](../../../references/human-audit.md): `manuscript/sections/<section>.md` or `.tex`.

## Verify

- Every quantitative claim and citation traces to verified inputs or is explicitly marked `[TBD]`; prose matches outline scope without overclaiming.

## References

- [research-principles.md](../../../references/research-principles.md) — shared purity, evidence and audit rules.
- [evidence-standards.md](../../../references/evidence-standards.md) — strict grounding of numbers and citations.
- [human-audit.md](../../../references/human-audit.md) — document consent and review standards.
