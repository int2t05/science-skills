# Science Skills（通用科研技能包）

[English](README.md) · [MIT](LICENSE) · [CI](https://github.com/int2t05/science-skills/actions/workflows/validate.yml)

面向 Claude Code、Codex、Antigravity、Cursor 等支持 Agent Skills 标准智能体的**纯净、简洁、通用**科研工作流技能包。
覆盖「选题立项 → 文献调研 → 实验设计 → 执行分析 → 论文写作 → 核查审稿 → 发表汇报」全研究周期，坚持证据优先、零幻觉引文与人类可审计文档原则。

## 安装

**Claude Code**

```text
/plugin marketplace add https://github.com/int2t05/science-skills
/plugin install science-skills@int2t05-science
```

**Codex（托管插件）**

```bash
codex plugin marketplace add https://github.com/int2t05/science-skills.git
codex plugin add science-skills@int2t05-science
```

**独立安装 / 其他宿主（需 Python 3.10+，支持 Windows）**

```bash
git clone https://github.com/int2t05/science-skills.git
cd science-skills
python scripts/install-skills.py
```

默认将自包含技能目录安装至 `~/.agents/skills`，自动打包共享原则文档并重写相对链接，不依赖软链接或宿主环境变量。
支持 `--skill literature-search --skill peer-review` 按需安装；详见 [安装与更新说明](.agents/install-block.md)。

## 技能目录（23 项）

| 阶段 | 技能 |
|---|---|
| `01-ideate` 选题立项 | `research-brainstorm` *(手动触发)*、`hypothesis-framing`、`grant-proposal` |
| `02-literature` 文献调研 | `literature-search`、`paper-reading`、`literature-synthesis` |
| `03-design` 研究设计 | `experiment-design`、`methodology-audit` |
| `04-execute` 执行分析 | `data-analysis`、`experiment-logging`、`scientific-plotting` |
| `05-write` 论文写作 | `paper-outline`、`manuscript-drafting`、`academic-polishing`、`latex-workflow` |
| `06-verify` 核查验证 | `citation-audit`、`reproducibility-check`、`peer-review` |
| `07-publish` 发表交流 | `rebuttal-writing`、`academic-presentation`、`research-handoff` *(手动触发)* |
| `meta` 元技能 | `using-skills`、`skill-authoring` |

## 校验与测试

```bash
python scripts/gen-agents-yaml.py
python scripts/validate-skills.py
python -m unittest discover -s test -v
```

更多说明：[路由表](AGENTS.md) · [产物矩阵](docs/skill-outputs.md) · [常用提示词](docs/workflow-prompts.md) · [科研原则](references/research-principles.md)
