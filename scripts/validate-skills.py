#!/usr/bin/env python3
"""校验 science-skills 仓库结构、frontmatter、适配器同步、安全模式与引用完整性。"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PHASES = [
    "meta",
    "01-ideate",
    "02-literature",
    "03-design",
    "04-execute",
    "05-write",
    "06-verify",
    "07-publish",
]
DISALLOWED_FM = re.compile(
    r"^(license|metadata|category|priority|agents|dependencies|tags|validation|origin|allowed-tools|model|user-invocable|argument-hint):",
    re.I | re.M,
)
KEBAB = re.compile(r"^[a-z][a-z0-9]*(-[a-z0-9]+)*$")
MD_INJECTION = re.compile(r"⚠️ CRITICAL REQUIREMENT|THE SKILL WILL NOT WORK|必须先执行")
SCRIPT_THREAT = re.compile(
    r"nc -e |/dev/tcp/|mkfifo|socat |base64 -d|curl.*\| *bash|wget.*\| *bash|"
    r"ghp_[0-9a-f]{36}|AKIA[0-9A-Z]{16}|sk-ant-|BEGIN.*PRIVATE KEY|"
    r"~/\.(ssh|aws|kube|gnupg|netrc)|crontab -|authorized_keys|rm -rf /|rm -rf ~"
)


def main() -> int:
    errors = []
    skill_dirs = []
    seen_triggers = {}

    for phase in PHASES:
        phase_dir = ROOT / "skills" / phase
        if not phase_dir.is_dir():
            errors.append(f"Missing phase directory: skills/{phase}")
            continue
        for skill_dir in sorted(p for p in phase_dir.iterdir() if p.is_dir()):
            skill_md = skill_dir / "SKILL.md"
            if not skill_md.is_file():
                errors.append(f"{skill_dir}: missing SKILL.md")
                continue
            skill_dirs.append(skill_dir)
            text = skill_md.read_text(encoding="utf-8")
            m = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S)
            if not m:
                errors.append(f"{skill_md}: missing YAML frontmatter")
                continue
            fm = m.group(1)
            bad = DISALLOWED_FM.findall(fm)
            if bad:
                errors.append(f"{skill_md}: disallowed frontmatter keys: {bad}")
            name_m = re.search(r"^name:\s*(.+)$", fm, re.M)
            desc_m = re.search(r"^description:\s*(.+)$", fm, re.M)
            if not name_m:
                errors.append(f"{skill_md}: missing name")
            if not desc_m:
                errors.append(f"{skill_md}: missing description")
            if name_m:
                fm_name = name_m.group(1).strip()
                if fm_name != skill_dir.name:
                    errors.append(f"{skill_md}: name '{fm_name}' != dir '{skill_dir.name}'")
                if not KEBAB.match(skill_dir.name):
                    errors.append(f"{skill_dir}: not kebab-case")
            if desc_m:
                desc = desc_m.group(1).strip()
                if len(desc) > 1024:
                    errors.append(f"{skill_md}: description exceeds 1024 chars")
                if not re.search(r"Triggers on|触发", desc, re.I):
                    errors.append(f"{skill_md}: description lacks trigger phrasing")
                for phrase in re.findall(r'"([^"]+)"', desc):
                    key = phrase.lower()
                    if key in seen_triggers:
                        errors.append(f"{skill_md}: duplicate trigger '{phrase}' (already in {seen_triggers[key]})")
                    else:
                        seen_triggers[key] = skill_dir.name

            for heading in ("## When to use", "## Steps", "## Verify", "## References"):
                if f"\n{heading}" not in text:
                    errors.append(f"{skill_md}: missing '{heading}'")

            wtu = re.search(r"## When to use\s*(.*?)(?:\n## |\Z)", text, re.S)
            if not wtu or not re.search(r"Not for|NOT for|When NOT to use|不用于", wtu.group(1)):
                errors.append(f"{skill_md}: When to use lacks negative boundary (**Not for:**)")

            if "research-principles.md" not in text:
                errors.append(f"{skill_md}: does not link research-principles.md")

            # Codex adapter sync
            yaml_file = skill_dir / "agents" / "openai.yaml"
            if not yaml_file.is_file():
                errors.append(f"{skill_md}: missing agents/openai.yaml (run python scripts/gen-agents-yaml.py)")
            else:
                ytext = yaml_file.read_text(encoding="utf-8")
                for key in ("interface:", "display_name:", "short_description:"):
                    if key not in ytext:
                        errors.append(f"{yaml_file}: missing {key}")
                dmi = bool(re.search(r"^disable-model-invocation:\s*true", fm, re.M | re.I))
                aii = bool(re.search(r"allow_implicit_invocation:\s*false", ytext, re.I))
                if dmi != aii:
                    errors.append(f"{skill_md}: invocation policy mismatch with {yaml_file}")

            # Dead relative links inside SKILL.md
            prose = re.sub(r"^\s*```[^\n]*\n.*?^\s*```\s*$", "", text, flags=re.M | re.S)
            prose = re.sub(r"`[^`\n]*`", "", prose)
            for link in re.findall(r"\]\(([^\s()]+)\)", prose):
                if link.startswith("#") or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", link):
                    continue
                target = (skill_md.parent / link.split("#")[0]).resolve()
                if not target.is_file():
                    errors.append(f"{skill_md}: broken relative link '{link}'")

            # Security scan
            for f in skill_dir.rglob("*"):
                if not f.is_file():
                    continue
                content = f.read_text(encoding="utf-8", errors="ignore")
                if f.suffix == ".md":
                    if MD_INJECTION.search(content):
                        errors.append(f"{f}: prompt-injection phrase detected")
                else:
                    if SCRIPT_THREAT.search(content):
                        errors.append(f"{f}: suspicious script pattern detected")

    # Manifest sync
    claude_manifest = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    actual_rel = {"./" + d.relative_to(ROOT).as_posix() for d in skill_dirs}
    manifest_set = set(claude_manifest.get("skills", []))
    for missing in sorted(actual_rel - manifest_set):
        errors.append(f"On disk but missing in .claude-plugin/plugin.json: {missing}")
    for extra in sorted(manifest_set - actual_rel):
        errors.append(f"In .claude-plugin/plugin.json but missing on disk: {extra}")

    # AGENTS.md and docs/skill-outputs.md coverage
    agents_text = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    outputs_text = (ROOT / "docs/skill-outputs.md").read_text(encoding="utf-8")
    for d in skill_dirs:
        if f"`{d.name}`" not in agents_text:
            errors.append(f"AGENTS.md missing routing entry for `{d.name}`")
        if f"`{d.name}`" not in outputs_text:
            errors.append(f"docs/skill-outputs.md missing output entry for `{d.name}`")

    print(f"Skills validated: {len(skill_dirs)}")
    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
