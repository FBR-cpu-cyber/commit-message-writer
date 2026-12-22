# commit-message-writer

A WorkBuddy Skill that drafts clear, Conventional Commits-compliant Git commit messages from staged changes or a supplied diff.

## What it does

- Inspects `git diff --cached` (or a provided diff) to see exactly what changed.
- Classifies the change into a Conventional Commits type (`feat`, `fix`, `docs`, ...).
- Writes a concise subject plus optional body and footer, following the spec.
- Present the message for copy-paste; it never commits unless explicitly asked.

## Contents

```
commit-message-writer/
├── SKILL.md                          # Skill instructions and workflow
├── references/
│   └── conventional_commits.md       # Type table, grammar, and examples
└── scripts/
    └── summarize_diff.py             # Summarize staged diff or patch file
```

## Install

Copy this folder into one of:

- `~/.workbuddy/skills/commit-message-writer/` (user scope)
- `<project>/.workbuddy/skills/commit-message-writer/` (project scope)

## Example usage

> "帮我根据当前改动写个 commit message"

The skill reads the staged diff, summarizes it, and proposes:

```
feat(auth): add OAuth2 login flow

Refs #42
```

## Helper script

```bash
python scripts/summarize_diff.py --staged        # summarize staged changes
python scripts/summarize_diff.py --diff patch.diff
```

---

Released under the MIT License.
