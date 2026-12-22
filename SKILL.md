---
name: commit-message-writer
description: Generate clear, convention-compliant Git commit messages from staged changes or a diff. This skill should be used when a user asks to write, draft, or improve a commit message, summarize code changes into a commit, or follow the Conventional Commits specification. Triggers include "write a commit message", "帮我写 commit", "生成提交信息", "what should I name this commit", or any request to describe a set of code changes for version control.
agent_created: true
---

# Commit Message Writer

## Overview

Produce a single, high-quality commit message that accurately describes a set of code changes and conforms to the Conventional Commits specification. The skill inspects the actual changes (staged diff or supplied diff), classifies the change type, determines scope, and drafts a concise subject plus an optional body and footer.

## Workflow

### Step 1: Gather the changes

Determine what changed before writing anything:

1. Prefer the staged diff: run `git diff --cached` to read what will actually be committed.
2. If nothing is staged, run `git diff` for unstaged changes and note that the message describes the working tree.
3. If the user pasted a diff or described the change, use that instead.
4. Run `git status --short` to see the affected files.

To get a compact structured summary of the changes, run the bundled helper:

```bash
python scripts/summarize_diff.py --staged
python scripts/summarize_diff.py --diff path/to/patch.diff
```

The helper prints the detected change type hints, affected files with add/modify/delete status, and line statistics. Use it as a starting point, then read the actual diff hunks for detail.

### Step 2: Classify the change

Map the change to a Conventional Commits type. Consult `references/conventional_commits.md` for the full rules and examples. Quick reference:

- `feat` — a new user-facing feature or capability
- `fix` — a bug fix
- `docs` — documentation only
- `style` — formatting, whitespace, semicolons; no behavior change
- `refactor` — code restructuring without behavior change
- `perf` — a performance improvement
- `test` — adding or fixing tests
- `build` — build system or dependency changes
- `ci` — CI configuration or scripts
- `chore` — maintenance that fits none of the above

If one commit mixes several types, identify the dominant purpose. If it genuinely mixes unrelated concerns, advise the user to split it into multiple commits.

### Step 3: Draft the message

Follow this structure:

```
<type>(<scope>): <subject>

<body>

<footer>
```

Rules:

1. **Subject** — imperative mood ("add", not "added" or "adds"), lowercase first letter, no trailing period, under 50 characters. Describe *what* changed, not *why*.
2. **Scope** — optional; a short noun for the affected area (e.g. `auth`, `parser`, `api`). Omit when the change is broad.
3. **Body** — optional; explain *why* and *how*, wrapped at 72 characters. Include only non-obvious context that a future reader would need.
4. **Footer** — optional; reference issues (`Refs #123`, `Closes #456`) or note breaking changes (`BREAKING CHANGE: ...`).
5. For a breaking change, append `!` after the type/scope (`feat(api)!: ...`) and add a `BREAKING CHANGE:` footer.

### Step 4: Validate and present

1. Re-read the diff and confirm the message covers every meaningful change and makes no claims the diff does not support.
2. Check subject length, mood, and casing.
3. Present the final message inside a fenced code block so it can be copied directly, and briefly note the chosen type/scope.
4. Do not run `git commit` unless the user explicitly asks.

## Resources

### scripts/

- `summarize_diff.py` — Summarizes staged changes or a patch file into change-type hints, file statuses, and line statistics. Run with `--staged` or `--diff <path>`.

### references/

- `conventional_commits.md` — Full Conventional Commits type table, grammar rules, and worked examples. Load when a precise or non-obvious classification is needed.
