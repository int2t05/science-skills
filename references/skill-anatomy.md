# Skill Anatomy

Skills add task-specific research workflows and reliable decision boundaries. They are not textbooks or mandatory itineraries.

## Layout

`skills/<phase>/<name>/SKILL.md` contains the lean workflow; `references/` carries depth loaded on demand. `agents/openai.yaml` is generated Codex metadata.
Use source-relative Markdown links. Shared resources are linked relative to the skill directory; the installer copies and rewrites external dependencies into a self-contained skill. Never require a host-specific root variable.

## Frontmatter

Required: `name` and `description`. Optional: `disable-model-invocation: true` for intentionally user-invoked workflows.
Names match kebab-case directories. Describe the specific intent in one short sentence, followed by a small `Triggers on` list including a relevant Chinese phrase.
Do not enumerate all methods or broaden triggers to every task in the domain. Quoted trigger phrases are unique across the pack.
Descriptions must fit the host limit; favor about one hundred characters, with the first clause between 25 and 64 characters for the Codex skill picker.

## Body

- `## When to use`: intent and a `**Not for:**` boundary naming adjacent workflows.
- `## Steps`: practical actions, inputs and consequential choices. No repeated general principles or textbook knowledge the model already supplies.
- `## Verify`: observable evidence corresponding to the actions. Make unavailable checks explicit.
- `## References`: shared research principles and relevant task references, with brief load conditions.

Target 15–120 lines; move depth into per-skill `references/`. Keep skill-owned references one level deep where practical.
An optional reference must not silently introduce mandatory subagents, commits, output files or approvals contrary to the main workflow.

## Outputs and human review

Use `**Output:**` for useful durable artifacts; behavior-only skills omit it.
Paths are suggestions, not automatic authorization. Confirm document purpose and path under [human-audit.md](human-audit.md), then preserve that authorization across the task.
Keep output declarations and [the matrix](../docs/skill-outputs.md) aligned.

## Shared references

Every skill links [research-principles.md](research-principles.md). Artifact-producing skills link [human-audit.md](human-audit.md). Evidence-heavy skills link [evidence-standards.md](evidence-standards.md).
English skill instructions support cross-platform use; Chinese trigger phrases and reader-oriented outputs support bilingual research workflows.

## Maintenance and verification

1. Define representative research tasks and check neighboring skill boundaries.
2. Update metadata, workflow and necessary references, keeping names stable unless a change is explicitly intended.
3. Synchronize plugin manifests, `AGENTS.md`, `using-skills`, README catalogs and `docs/skill-outputs.md` when names or outputs change.
4. Generate adapters with `python scripts/gen-agents-yaml.py` and validate with `python scripts/validate-skills.py` (or `bash scripts/validate-skills.sh`).
5. Run `python -m unittest discover -s test -v` to exercise self-contained installation and conflict handling.
