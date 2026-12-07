#!/usr/bin/env python3
"""为每个科研技能生成 Codex 适配器 agents/openai.yaml。

读取每个 skills/<phase>/<name>/SKILL.md 的 frontmatter 并输出：
  interface:
    display_name: <Title Case / acronym>
    short_description: <first clause of description>
  policy:                       # 仅用户手动触发技能
    allow_implicit_invocation: false
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"

ACRONYMS = {"ai", "ml", "qa", "pdf", "doi", "api", "ci", "cd", "pr", "ui"}
SPECIAL_NAMES = {"latex": "LaTeX"}


def display_name(slug: str) -> str:
    """将 kebab-case 技能名转换为可读显示名。"""
    parts = []
    for tok in slug.split("-"):
        if tok in SPECIAL_NAMES:
            parts.append(SPECIAL_NAMES[tok])
        elif tok in ACRONYMS:
            parts.append(tok.upper())
        else:
            parts.append(tok.capitalize())
    return " ".join(parts)


def short_description(desc: str) -> str:
    """截取 description 首句用于 Codex 技能选择器（25–64 字符）。"""
    d = desc.strip()
    d = re.sub(r"^Use (?:when|before|after) (?:the user (?:wants to |asks for )?)?", "", d, flags=re.I)
    d = re.split(r"\. |\bTriggers on\b|\bUse when\b|\bMentions\b", d, maxsplit=1)[0]
    d = d.strip().rstrip(".")
    if d:
        d = d[0].upper() + d[1:]
    if len(d) > 64:
        d = d[:63].rsplit(" ", 1)[0].rstrip(",;:") + "…"
    return d


def parse_frontmatter(text: str):
    """解析 SKILL.md 顶部 YAML frontmatter。"""
    m = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S)
    if not m:
        return None
    fm = m.group(1)
    name = re.search(r"^name:\s*(.+)$", fm, re.M)
    desc = re.search(r"^description:\s*(.+)$", fm, re.M)
    dmi = re.search(r"^disable-model-invocation:\s*(true|false)", fm, re.M)
    if not name or not desc:
        return None
    return {
        "name": name.group(1).strip(),
        "description": desc.group(1).strip(),
        "user_invoked": bool(dmi and dmi.group(1) == "true"),
    }


def yaml_double_quoted(s: str) -> str:
    """转义并包裹为 YAML 双引号字符串。"""
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def render_yaml(meta: dict) -> str:
    """渲染 agents/openai.yaml 内容。"""
    lines = [
        "interface:",
        f"  display_name: {yaml_double_quoted(display_name(meta['name']))}",
        f"  short_description: {yaml_double_quoted(short_description(meta['description']))}",
    ]
    if meta["user_invoked"]:
        lines.append("policy:")
        lines.append("  allow_implicit_invocation: false")
    return "\n".join(lines) + "\n"


def main():
    count = 0
    errors = []
    for skill_md in sorted(SKILLS_DIR.glob("*/*/SKILL.md")):
        text = skill_md.read_text(encoding="utf-8")
        meta = parse_frontmatter(text)
        if not meta:
            errors.append(f"  {skill_md}: could not parse frontmatter")
            continue
        agents_dir = skill_md.parent / "agents"
        agents_dir.mkdir(exist_ok=True)
        out = agents_dir / "openai.yaml"
        out.write_text(render_yaml(meta), encoding="utf-8", newline="\n")
        count += 1
    print(f"Generated {count} agents/openai.yaml files")
    if errors:
        print("Errors:", file=sys.stderr)
        for e in errors:
            print(e, file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
