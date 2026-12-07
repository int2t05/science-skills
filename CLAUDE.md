# Maintainer Instructions

This is a cross-platform general-purpose scientific research skill pack. Read [AGENTS.md](AGENTS.md) for routing and [references/research-principles.md](references/research-principles.md) for shared discipline.

## Maintain

- Source skills use `skills/<phase>/<name>/SKILL.md`; follow [skill-anatomy.md](references/skill-anatomy.md).
- Keep workflow instructions concise and domain-agnostic; place checklists and rubrics in per-skill `references/`.
- Shared links are relative to the source file, never a host environment variable.
- Confirm document paths and apply [human-audit.md](references/human-audit.md); suggested output paths do not authorize creation.
- Update manifests, `AGENTS.md`, `using-skills`, README catalogs and `docs/skill-outputs.md` when skill names or artifact contracts change.

## Verify

```bash
python scripts/gen-agents-yaml.py
python scripts/validate-skills.py
python -m unittest discover -s test -v
```

Structural checks and installer tests do not prove model quality; evaluate real research tasks separately.

## Release

- Do not commit, push, tag or publish without user authorization.
- Keep `.claude-plugin/plugin.json` and `.codex-plugin/plugin.json` versions in sync when releasing.
