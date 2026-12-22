# Conventional Commits Reference

## Grammar

```
<type>[optional scope][!]: <description>

[optional body]

[optional footer(s)]
```

The `!` immediately after the type/scope marks a breaking change and MUST be accompanied by a `BREAKING CHANGE:` footer.

## Types

| Type | Use when |
|------|----------|
| `feat` | A new feature or capability is added |
| `fix` | A bug is fixed |
| `docs` | Documentation-only changes |
| `style` | Formatting, whitespace, quotes, semicolons — no behavior change |
| `refactor` | Code changed without adding a feature or fixing a bug |
| `perf` | A change that improves performance |
| `test` | Adding or correcting tests |
| `build` | Build system, tooling, or dependency changes |
| `ci` | CI configuration and scripts |
| `chore` | Maintenance tasks that fit no other type |
| `revert` | Reverts a previous commit |

## Subject rules

- Imperative mood: "add", "fix", "remove" (not "added", "fixes", "adding").
- Lowercase first letter.
- No trailing period.
- Keep under 50 characters.
- Describe what changed, not why (the "why" belongs in the body).

## Body rules

- Explain motivation and contrast with previous behavior.
- Wrap at 72 characters.
- Free-form; not limited to the cause/effect style.

## Footer rules

- Issue references: `Refs #123`, `Closes #456`, `Fixes #789`.
- Breaking changes: `BREAKING CHANGE: <description of the change and rationale>`.

## Examples

```
feat(auth): add OAuth2 login flow

fix(parser): handle empty input without raising

docs: update installation instructions for v2

feat(api)!: switch to v2 endpoints

BREAKING CHANGE: the /v1 endpoints have been removed. Clients must
migrate to /v2 before upgrading.

chore(deps): bump lodash from 4.17.20 to 4.17.21
```

## Multi-type commits

If a single change set spans multiple types, prefer the dominant intent. If the concerns are genuinely unrelated, recommend splitting into separate commits — one type per commit keeps history readable and enables clean reverts.
