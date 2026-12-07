---
name: citation-audit
description: Verify bibliography metadata and attributed claims against primary sources. Triggers on "citation audit", "引文核查".
---

# Citation Audit

## When to use

- Audit a manuscript's reference list and in-text citations to detect fabricated references, metadata errors and misattributed claims.

**Not for:** `literature-search` for finding new papers; `latex-workflow` for fixing BibTeX syntax errors only.

## Steps

1. Extract all in-text citations, attributed claims and bibliography entries (`.bib`, `.tex`, `.md` or PDF).
2. Verify each reference's existence and metadata (title, authors, year, venue, DOI/arXiv/PMID) against authoritative registries (CrossRef, OpenAlex, PubMed, arXiv).
3. For key attributed claims, inspect the primary cited paper and classify entailment as `SUPPORTED`, `PARTIAL`, `CONTRADICTED` or `UNVERIFIED` per [audit-protocol.md](references/audit-protocol.md).
4. Report exact discrepancies with corrected bibliographic fields and flag every unverified or paywalled source explicitly.

**Output:** Suggested path, subject to [human audit](../../../references/human-audit.md): `docs/verify/citation-audit.md`.

## Verify

- Every reference is checked against primary metadata or marked `UNVERIFIED`; no fabricated replacement citations are introduced.

## References

- [research-principles.md](../../../references/research-principles.md) — shared purity, evidence and audit rules.
- [evidence-standards.md](../../../references/evidence-standards.md) — primary-source verification rules.
- [human-audit.md](../../../references/human-audit.md) — risk-based audit reporting.
- [references/audit-protocol.md](references/audit-protocol.md) — status taxonomy and verification checklist.
