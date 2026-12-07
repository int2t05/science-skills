---
name: scientific-plotting
description: Create publication-grade scientific figures from reproducible scripts. Triggers on "scientific figure", "科研绘图".
---

# Scientific Plotting

## When to use

- Design and generate clear, publication-ready scientific plots, multi-panel figures and diagrams directly from data scripts.

**Not for:** `data-analysis` for statistical modeling; `academic-presentation` for slide deck structuring.

## Steps

1. Confirm target venue layout (single/double column width, DPI, vector format PDF/SVG + PNG preview) and the exact claim each panel must convey.
2. Choose honest visual encodings: show data distributions or error bars (explicitly labeled SD/SE/CI), avoid truncated axes that exaggerate differences and use colorblind-safe palettes.
3. Generate figures from deterministic scripts reading exported analysis tables; never hand-edit plotted numbers.
4. Inspect rendered output visually for overlapping labels, readable font sizes at print scale, consistent units and clear legends/captions.

**Output:** Suggested path, subject to [human audit](../../../references/human-audit.md): `figures/` scripts and exported vector/raster assets.

## Verify

- Figure scripts reproduce all panels cleanly from data; labels, units, error-bar definitions and color contrast pass [figure-checklist.md](references/figure-checklist.md).

## References

- [research-principles.md](../../../references/research-principles.md) — shared purity, evidence and audit rules.
- [evidence-standards.md](../../../references/evidence-standards.md) — honest uncertainty and data traceability.
- [human-audit.md](../../../references/human-audit.md) — document consent and review standards.
- [references/figure-checklist.md](references/figure-checklist.md) — print-scale readability, color and encoding checks.
