# Installation and Updates

## Claude Code

```text
/plugin marketplace add https://github.com/int2t05/science-skills
/plugin install science-skills@int2t05-science
```

## Codex (managed plugin)

```bash
codex plugin marketplace add https://github.com/int2t05/science-skills.git
codex plugin add science-skills@int2t05-science
```

Update with `codex plugin marketplace upgrade int2t05-science`, then `codex plugin add science-skills@int2t05-science`.

## Standalone skills (Codex, Antigravity, Cursor, Gemini CLI, OpenCode)

Requires Python 3.10+ (including Windows):

```bash
python scripts/install-skills.py
```

Options:

- `--dest <path>`: install to a custom skills directory (default: `~/.agents/skills`).
- `--skill <name>`: install only selected skills (repeatable).
- `--replace`: update skills previously installed by this script.

The installer copies each skill and bundles referenced shared files under `_pack/`, rewriting Markdown links so every installed skill folder is self-contained without symlinks or host root variables. Local edits are detected via `.science-skills.json` SHA-256 hashes and preserved even with `--replace`.
