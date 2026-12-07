---
name: reproducibility-check
description: Audit code, environments, seeds, and manuscript numbers for consistency. Triggers on "reproducibility check", "可复现性检查".
---

# Reproducibility Check

## When to use

- Verify before submission or artifact release that code, environment specs, data paths and reported manuscript numbers match and reproduce cleanly.

**Not for:** `methodology-audit` for conceptual design flaws; `citation-audit` for bibliography verification.

## Steps

1. Inspect repository layout, dependency manifests, random seeds, dataset download/checksum instructions and entry scripts.
2. Execute available end-to-end or smoke reproduction commands in a clean environment; record exact command outputs and unavailable hardware/data checks.
3. Cross-check every reported number in manuscript text, tables and figures against script-generated outputs to catch stale or rounded-wrong values.
4. Verify no secrets, absolute local paths or unarchived temporary files leak into the release package.

**Output:** Suggested path, subject to [human audit](../../../references/human-audit.md): `docs/verify/reproducibility-report.md`.

## Verify

- Executed checks, skipped/unavailable checks and any number or dependency mismatches are listed explicitly with file and line references.

## References

- [research-principles.md](../../../references/research-principles.md) — shared purity, evidence and audit rules.
- [evidence-standards.md](../../../references/evidence-standards.md) — numerical integrity and reproducibility minimums.
- [human-audit.md](../../../references/human-audit.md) — audit report structure and human sign-off.
