---
name: latex-workflow
description: Build, diagnose, and format reproducible LaTeX academic manuscripts. Triggers on "latex manuscript", "LaTeX排版".
---

# LaTeX Workflow

## When to use

- Configure journal/conference LaTeX templates, fix compilation or BibTeX/Biber errors, resolve layout overflows and verify clean PDF builds.

**Not for:** `manuscript-drafting` for writing scientific content; `citation-audit` for verifying bibliographic accuracy.

## Steps

1. Inspect the project entry file, compiler (`pdflatex`, `xelatex`, `lualatex`, `latexmk`), bibliography engine (`bibtex`/`biber`) and venue class/style requirements.
2. Run a clean build and triage errors and warnings in order: syntax/package errors, undefined citations/references, overfull/underfull boxes and float placement.
3. Fix root causes cleanly (proper packages, `\label`/`\ref` hygiene, consistent macros, table alignment) without brittle spacing hacks that violate venue templates.
4. Verify page limits, anonymous submission stripping (if double-blind) and clean reproducibility from source files.

**Output:** Cleanly compiling manuscript under `manuscript/` (confirmed path).

## Verify

- Full LaTeX + bibliography build exits 0 with zero undefined citations/references and meets venue page and formatting limits.

## References

- [research-principles.md](../../../references/research-principles.md) — shared purity, evidence and audit rules.
- [human-audit.md](../../../references/human-audit.md) — document consent and review standards.
