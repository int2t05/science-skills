---
name: literature-search
description: Design reproducible literature queries and transparent screening logs. Triggers on "literature search", "系统文献检索".
---

# Literature Search

## When to use

- Build Boolean search queries, define inclusion/exclusion criteria and record a reproducible paper screening log.

**Not for:** `paper-reading` for dissecting one paper; `literature-synthesis` for multi-paper comparison and gap analysis.

## Steps

1. Define the research question, date window, target databases (e.g., OpenAlex, PubMed, arXiv, CrossRef, ACL Anthology) and language scope.
2. Construct structured Boolean queries with synonyms, controlled vocabulary and exclusion terms; record exact query strings and run dates.
3. Apply explicit inclusion and exclusion criteria across title/abstract screening and full-text triage; log counts and exclusion reasons.
4. Capture verifiable identifiers (DOI, arXiv ID, PMID, URL) for every retained record; report unavailable databases or paywalls explicitly.

**Output:** Suggested path, subject to [human audit](../../../references/human-audit.md): `docs/literature/search-log.md`.

## Verify

- Every retained paper has a verifiable primary identifier; search queries, date range and screening counts are reproducible.

## References

- [research-principles.md](../../../references/research-principles.md) — shared purity, evidence and audit rules.
- [evidence-standards.md](../../../references/evidence-standards.md) — source grounding and access-gap reporting.
- [human-audit.md](../../../references/human-audit.md) — document consent and review standards.
