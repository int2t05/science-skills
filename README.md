# Science Skills

[中文](README.zh-CN.md) · [MIT](LICENSE) · [CI](https://github.com/int2t05/science-skills/actions/workflows/validate.yml)

Task-focused general-purpose scientific research skills for Claude Code, Codex, Antigravity, Cursor and other agents that read Agent Skills.
Designed to be pure, concise, evidence-first and human-auditable across the full research lifecycle — without domain bloat or runtime lock-in.

## Install

**Claude Code**

```text
/plugin marketplace add https://github.com/int2t05/science-skills
/plugin install science-skills@int2t05-science
```

**Codex** — managed plugin:

```bash
codex plugin marketplace add https://github.com/int2t05/science-skills.git
codex plugin add science-skills@int2t05-science
```

**Standalone skills / other hosts** — Python 3.10+, including Windows:

```bash
git clone https://github.com/int2t05/science-skills.git
cd science-skills
python scripts/install-skills.py
```

Installs self-contained skill folders into `~/.agents/skills`. Shared references are bundled under `_pack/` with rewritten relative links; no symlinks or host root variables are required.
Use `--skill literature-search --skill peer-review` to install a subset. See [installation and updates](.agents/install-block.md).

## Use

Start at the exact research task you need; a quick citation check or single-paper read does not need a full lifecycle.
`research-brainstorm` and `research-handoff` require explicit user invocation. Use `using-skills` when routing is uncertain.
Confirm document paths before creating or moving files. Technical verification and researcher sign-off remain separate states.

[Task prompts](docs/workflow-prompts.md) · [Routing](AGENTS.md) · [Output matrix](docs/skill-outputs.md) · [Shared principles](references/research-principles.md)

## Catalog (23 Skills)

| Phase | Skills |
|---|---|
| `01-ideate` | `research-brainstorm` *(user)*, `hypothesis-framing`, `grant-proposal` |
| `02-literature` | `literature-search`, `paper-reading`, `literature-synthesis` |
| `03-design` | `experiment-design`, `methodology-audit` |
| `04-execute` | `data-analysis`, `experiment-logging`, `scientific-plotting` |
| `05-write` | `paper-outline`, `manuscript-drafting`, `academic-polishing`, `latex-workflow` |
| `06-verify` | `citation-audit`, `reproducibility-check`, `peer-review` |
| `07-publish` | `rebuttal-writing`, `academic-presentation`, `research-handoff` *(user)* |
| `meta` | `using-skills`, `skill-authoring` |

## Verify and contribute

```bash
python scripts/gen-agents-yaml.py
python scripts/validate-skills.py
python -m unittest discover -s test -v
```

CI checks schema, frontmatter boundaries, Codex adapter sync, security patterns, manifest sync, broken links and self-contained installation. Follow [skill anatomy](references/skill-anatomy.md) when authoring or updating a skill.

## Layout

- `skills/`: phase-organized universal research workflows, optional references and generated Codex adapters.
- `references/`: shared research principles, evidence standards, human-audit guidance and skill anatomy.
- `scripts/` and `test/`: adapter generation, static validation, portable installer and real filesystem tests.
- `.claude-plugin/`, `.codex-plugin/`, `.agents/` and `hooks/`: multi-host plugin manifests and session-start principles hook.
- `docs/`: output contract matrix and reusable task prompts.
