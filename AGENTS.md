# AGENTS.md

Universal entry point for AI agents working with `science-skills` — Claude Code, Codex, Antigravity, Cursor, Gemini CLI, OpenCode and any host that reads `AGENTS.md` or Agent Skills.

> **Scope:** This file orients agents *using* the `science-skills` pack. Reusable skills live under `skills/`; this file routes tasks to them and loads the shared research discipline.

## Read the research principles first

Once per session, unless already loaded, read [`references/research-principles.md`](references/research-principles.md). It defines shared purity, evidence-first verification, reproducibility, document consent and publication control.

> **Claude Code** injects these automatically at session start (SessionStart hook).
> **Other hosts** — read the file above once per session.

## Intent -> skill routing

Identify the research phase and load the matching skill. If uncertain, use `using-skills` in `skills/meta/`.

| Phase | Skill | Triggers on |
|---|---|---|
| meta | `using-skills` | "which research skill", "用哪个科研技能" |
| meta | `skill-authoring` | "author research skill", "编写科研技能" |
| 01-ideate | `research-brainstorm` | "research brainstorm", "科研选题发散" (*user-invoked*) |
| 01-ideate | `hypothesis-framing` | "frame hypothesis", "提出研究假设" |
| 01-ideate | `grant-proposal` | "grant proposal", "基金申请书", "开题报告" |
| 02-literature | `literature-search` | "literature search", "系统文献检索" |
| 02-literature | `paper-reading` | "critical paper reading", "论文精读" |
| 02-literature | `literature-synthesis` | "literature review", "文献综述" |
| 03-design | `experiment-design` | "experiment design", "实验设计", "消融实验" |
| 03-design | `methodology-audit` | "methodology audit", "方法论审计" |
| 04-execute | `data-analysis` | "statistical analysis", "科研数据分析" |
| 04-execute | `experiment-logging` | "experiment log", "实验记录", "失败归因" |
| 04-execute | `scientific-plotting` | "scientific figure", "科研绘图" |
| 05-write | `paper-outline` | "paper outline", "论文大纲" |
| 05-write | `manuscript-drafting` | "draft manuscript", "撰写论文正文" |
| 05-write | `academic-polishing` | "polish academic prose", "论文润色", "去AI味" |
| 05-write | `latex-workflow` | "latex manuscript", "LaTeX排版" |
| 06-verify | `citation-audit` | "citation audit", "引文核查" |
| 06-verify | `reproducibility-check` | "reproducibility check", "可复现性检查" |
| 06-verify | `peer-review` | "simulated peer review", "模拟审稿" |
| 07-publish | `rebuttal-writing` | "write rebuttal", "审稿回复" |
| 07-publish | `academic-presentation` | "research presentation", "组会汇报", "学术报告" |
| 07-publish | `research-handoff` | "research handoff", "研究交接" (*user-invoked*) |

Every skill's `## When to use` states an explicit `**Not for:**` negative boundary so adjacent tasks route cleanly without overlap.

## Invocation model

- **Model-invoked (default):** 21 skills activate autonomously on intent match.
- **User-invoked:** `research-brainstorm` and `research-handoff` set `disable-model-invocation: true` and `allow_implicit_invocation: false`. See [`.agents/invocation.md`](.agents/invocation.md).

## Conventions

- Skills live at `skills/<phase>/<name>/SKILL.md` (uppercase `SKILL.md`).
- Frontmatter: `name` + `description` (+ optional `disable-model-invocation`). Nothing else.
- Every skill links `references/research-principles.md` via source-relative Markdown links.
- Validate: `python scripts/gen-agents-yaml.py && python scripts/validate-skills.py && python -m unittest discover -s test -v`.
