# Evidence Standards

Shared verification rules for literature, statistics, numerical reporting and reproducibility across all research phases.

## Citation and source grounding

- Every citation must resolve to a verifiable primary record (DOI, arXiv ID, PubMed ID, ISBN or official dataset/URL) inspected directly, not recalled from memory.
- Distinguish primary empirical studies, reviews/preprints, software documentation and secondary summaries.
- Attribute claims strictly to what the cited source actually shows; do not stretch scope, sample population or effect direction.
- Mark unverified or paywalled sources explicitly as `UNVERIFIED (access unavailable)`.

## Data and numerical integrity

- Trace every number in prose, tables and figures to a reproducible script, raw dataset or primary source.
- Report exact sample sizes (`n`), units, uncertainty measures (SD, SE, 95% CI or IQR), test statistics and exact p-values where applicable.
- State data cleaning rules, exclusion criteria, missing-data handling and random seeds explicitly.
- Preserve negative, null and failed experimental results; never silently drop inconvenient runs.

## Statistical and methodological reporting

- State assumptions (normality, independence, homoscedasticity, i.i.d. splits, leakage guards) and verify or note when untested.
- Report effect sizes alongside statistical significance; note multiple-comparison corrections when testing multiple hypotheses.
- Separate confirmatory tests (pre-specified) from exploratory findings (post-hoc).

## Reproducibility minimum

- Record software/package versions, hardware/environment constraints, dataset versions/checksums and exact command lines.
- Separate read-only raw data from derived outputs; never mutate raw data files in place.
