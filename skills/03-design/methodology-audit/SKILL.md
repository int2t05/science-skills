---
name: methodology-audit
description: Audit study designs for confounders, data leakage, and statistical bias. Triggers on "methodology audit", "方法论审计".
---

# Methodology Audit

## When to use

- Stress-test a proposed or existing study design for internal/external validity threats, leakage, bias and statistical flaws.

**Not for:** `experiment-design` for drafting a protocol from scratch; `reproducibility-check` for verifying code and numerical artifacts.

## Steps

1. Inspect the protocol, data pipeline or methods section to identify sampling, splitting, control and measurement procedures.
2. Check for critical failure modes: train/test leakage, selection bias, unmeasured confounders, baseline under-tuning, p-hacking or inappropriate statistical assumptions.
3. Classify each finding by severity (`Critical`, `Major`, `Minor`), citing the exact step or code path and explaining the concrete impact on validity.
4. Propose minimal, feasible mitigations and distinguish fixes required before execution from limitations to disclose.

**Output:** Suggested path, subject to [human audit](../../../references/human-audit.md): `docs/experiments/methodology-audit.md`.

## Verify

- Each audit finding cites concrete protocol or code evidence, states its validity threat and pairs with a verifiable mitigation.

## References

- [research-principles.md](../../../references/research-principles.md) — shared purity, evidence and audit rules.
- [evidence-standards.md](../../../references/evidence-standards.md) — statistical validity and bias standards.
- [human-audit.md](../../../references/human-audit.md) — risk-based audit table conventions.
