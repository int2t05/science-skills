# Invocation Model

Every skill is either **model-invoked** (default: the agent activates it on matching intent) or **user-invoked** (fires only when the researcher explicitly invokes it).

## User-invoked skills

- `research-brainstorm`
- `research-handoff`

These set `disable-model-invocation: true` in `SKILL.md` frontmatter and `policy.allow_implicit_invocation: false` in `agents/openai.yaml`.

## Synchronization

Run `python scripts/gen-agents-yaml.py` after editing frontmatter. `scripts/validate-skills.py` verifies that `SKILL.md` and `agents/openai.yaml` stay in sync.
