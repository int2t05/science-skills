---
name: skill-authoring
description: Author, refine, and validate concise research skills in this pack. Triggers on "author research skill", "编写科研技能".
---

# Skill Authoring

## When to use

- Create, edit or audit a skill in `science-skills` while preserving purity, sharp boundaries and portable packaging.

**Not for:** `using-skills` for selecting an existing workflow; domain tasks executed with existing skills.

## Steps

1. Inspect neighboring skills and confirm the new or edited skill fills a real gap with a clean negative boundary (`**Not for:**`).
2. Follow [skill-anatomy.md](../../../references/skill-anatomy.md): keep `SKILL.md` lean (15–120 lines), place checklists or rubrics in `references/`, and use source-relative links only.
3. Ensure frontmatter contains only `name`, `description` (first clause 25–64 chars, unique quoted triggers with EN+ZH) and optional `disable-model-invocation: true`.
4. Synchronize `.claude-plugin/plugin.json`, `AGENTS.md`, `using-skills`, README catalogs and `docs/skill-outputs.md` when names or outputs change.
5. Regenerate adapters and run full validation and installation tests.

**Output:** `skills/<phase>/<name>/SKILL.md` and synchronized pack metadata.

## Verify

- `python scripts/gen-agents-yaml.py`, `python scripts/validate-skills.py` and `python -m unittest discover -s test -v` all exit 0.

## References

- [research-principles.md](../../../references/research-principles.md) — shared purity, evidence and audit rules.
- [skill-anatomy.md](../../../references/skill-anatomy.md) — schema, layout, triggers and maintenance rules.
- [human-audit.md](../../../references/human-audit.md) — document consent and review standards.
