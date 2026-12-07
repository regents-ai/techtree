---
name: gitmoji
description: 'Generates commit messages following the gitmoji convention (https://gitmoji.dev) — picks the right emoji for the intent of the change and writes a well-formed message. Use when asked to "write a gitmoji commit", "add an emoji to my commit message", "which gitmoji should I use", "gitmoji this change", or when a project uses gitmoji-style commit messages. Works from a git diff, staged changes, or a plain description of the change. Generates the message only — does not run git commands.'
license: MIT
---

# Gitmoji

Generates commit messages that follow the [gitmoji](https://gitmoji.dev/) convention. Every commit starts with an emoji that shows the intent of the change at a glance. You may get a diff, a list of staged files, or a plain description of a change. From it, this skill picks the single most appropriate gitmoji and writes a short, well-formed commit message around it.

This skill **only generates the message**. It never runs `git commit` or any other git command. The output is a message the user can copy and use.

## When to Use This Skill

- User says "write a gitmoji commit", "gitmoji this change", or "add an emoji to my commit message"
- User asks "which gitmoji should I use for this?"
- User pastes a git diff or describes a change in a project that uses gitmoji-style commit history
- User wants an expressive, scannable commit history using emojis

**When not to use:** some projects follow plain [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, ...) without emojis. For those, use the `conventional-commit` or `commit-message-storyteller` skill instead. If you are unsure which convention the project uses, ask the user for recent commit history (for example, the output of `git log --oneline -10`).

## Message Format

The gitmoji specification:

```
<intention> [scope?][:?] <message>
```

- **intention**: exactly one gitmoji expressing the goal of the commit
- **scope** *(optional)*: the section of the codebase affected, in parentheses
- **message**: a brief imperative explanation of the change

Examples:

```
✨ add multi-tenant support to the billing service
🐛 (auth) prevent token refresh loop on expired sessions
♻️ (api): extract pagination logic into shared helper
```

### Emoji Style: Unicode vs Shortcode

Gitmoji supports two equivalent notations:

| Style | Example | When to prefer |
|-------|---------|----------------|
| Unicode | `✨ add dark mode` | Default. Renders everywhere and keeps the subject line shorter. |
| Shortcode | `:sparkles: add dark mode` | Platforms that render shortcodes (GitHub, GitLab), or teams that grep commit logs by code |

**Match the repository's existing history.** If recent commits use `:sparkles:`-style shortcodes, generate shortcodes. Otherwise default to unicode emojis. If the user asks for the shortcode, always give the shortcode.

## How It Works

### Step 1: Understand the Change

Work from whatever the user provides:

1. **A git diff**: read it and identify what changed and why
2. **A list of staged/modified files**: infer intent from file names and paths
3. **A plain description**: use it directly

If the intent is genuinely ambiguous, ask one short clarifying question rather than guessing. For example, "updated auth.js" could be a fix, a feature, or a refactor.

If the user wants a bare answer (only the emoji or shortcode), do not ask. Pick the best fit from what you have.

### Step 2: Classify with the Decision Order

Go through this list from top to bottom and **stop at the first item that matches**. The generic intents ✨, 🐛 and ♻️ come last on purpose. A change that adds something or edits code often also matches a more specific item higher up, and the specific item wins.

1. **Urgent production fix.** Something is broken in production right now and the fix ships immediately ("since this morning", "in production", "hotfix", "goes out now"). Use 🚑️ `:ambulance:`.
2. **Security or privacy hole closed.** Use 🔒️ `:lock:`.
3. **Compiler, linter or type-checker warnings cleared** (ESLint, compiler warnings, clippy, mypy…). Use 🚨 `:rotating_light:`, even though code is edited. Warnings are not bugs.
4. **Dependency versions changed.** Use ⬆️ `:arrow_up:` to upgrade, ⬇️ `:arrow_down:` to downgrade, ➕ `:heavy_plus_sign:` to add, ➖ `:heavy_minus_sign:` to remove, and 📌 `:pushpin:` to pin. This applies whatever the motive (speed, security, features).
5. **Translations, languages, locales, or region-specific formatting** of dates, numbers or currency. Use 🌐 `:globe_with_meridians:`, even though users see something new.
6. **A configuration file edited** (`.prettierrc`, `.eslintrc`, `.editorconfig`, `tsconfig.json`, `*.config.*`, settings files). Use 🔧 `:wrench:`, even when the setting controls formatting. For CI pipeline config, use 👷 `:construction_worker:`.
7. **Only tests added or updated** (unit, integration, end-to-end), including tests adjusted to follow changed code. Use ✅ `:white_check_mark:`. Use 🧪 `:test_tube:` only for deliberately failing tests.
8. **Only documentation added or updated** (README, CONTRIBUTING, docs pages, comments). Use 📝 `:memo:`, even if the document is about tests, CI or setup.
9. **How the UI looks**: colours, spacing, margins, borders, rounded corners, fonts, visual layout, stylesheets, themes. Use 💄 `:lipstick:`.
10. **Source code rearranged or reformatted without logic changes**: import ordering or grouping, reordering functions, whitespace, indentation, running a formatter. Use 🎨 `:art:`.
11. **Typo fixed**: use ✏️ `:pencil2:`. **Files moved or renamed**: use 🚚 `:truck:`. **Code or files deleted**: use 🔥 `:fire:`.
12. **Wrong behavior corrected**: use 🐛 `:bug:`. A description that only states the faulty behavior ("X happened instead of Y") is a bug fix. Use 🩹 `:adhesive_bandage:` only for trivial, cosmetic-level fixes. When unsure between the two, choose 🐛.
13. **Something made faster or lighter**: use ⚡️ `:zap:`.
14. **Logic restructured with no behavior change** (extract a function, rename symbols, simplify internals): use ♻️ `:recycle:`.
15. **New capability for users**: use ✨ `:sparkles:`.

If nothing matches, check [`references/gitmoji-reference.md`](references/gitmoji-reference.md), which has the full official list of 75 gitmojis.

### Valid Shortcodes

Only use shortcodes from this table or the reference file. **Never invent one.** There is no `:test:`, `:feature:`, `:fix:`, `:docs:`, `:style:`, `:i18n:` or `:config:`.

| Emoji | Shortcode | Intent |
|-------|-----------|--------|
| ✨ | `:sparkles:` | Introduce new features |
| 🐛 | `:bug:` | Fix a bug |
| 🚑️ | `:ambulance:` | Critical hotfix |
| 🩹 | `:adhesive_bandage:` | Simple fix for a non-critical issue |
| 📝 | `:memo:` | Add or update documentation |
| ✏️ | `:pencil2:` | Fix typos |
| ♻️ | `:recycle:` | Refactor code (no behavior change) |
| ✅ | `:white_check_mark:` | Add, update, or pass tests |
| 🧪 | `:test_tube:` | Add a failing test |
| ⚡️ | `:zap:` | Improve performance |
| 🎨 | `:art:` | Improve structure / format of the code |
| 🔥 | `:fire:` | Remove code or files |
| 🚚 | `:truck:` | Move or rename files |
| 🔒️ | `:lock:` | Fix security or privacy issues |
| ⬆️ / ⬇️ | `:arrow_up:` / `:arrow_down:` | Upgrade / downgrade dependencies |
| ➕ / ➖ | `:heavy_plus_sign:` / `:heavy_minus_sign:` | Add / remove a dependency |
| 📌 | `:pushpin:` | Pin dependencies |
| 🔧 | `:wrench:` | Add or update configuration files |
| 👷 | `:construction_worker:` | Add or update CI build system |
| 💄 | `:lipstick:` | Add or update the UI and style files |
| 💥 | `:boom:` | Introduce breaking changes |
| 🚨 | `:rotating_light:` | Fix compiler / linter warnings |
| 🌐 | `:globe_with_meridians:` | Internationalization and localization |
| 🚀 | `:rocket:` | Deploy stuff (never for new features) |

### Step 3: Resolve Common Confusions

- **🎨 vs 💄:** 🎨 is about how the *source code* is laid out. 💄 is about how the *product looks*. A CSS colour or spacing change is 💄.
- **🎨 vs ♻️:** reordering, regrouping or reformatting code without touching logic is 🎨. Changing how the logic is organized is ♻️.
- **🎨 vs 🔧:** editing a formatter's config file is 🔧. Applying formatting to the code is 🎨.
- **🐛 vs ♻️:** if behavior was wrong before the change and right after it, it is 🐛, never ♻️.
- **🐛 vs 🚨 / 🚑️ / 🔒️:** use 🚨 for warnings, 🚑️ for urgent production fixes, and 🔒️ for security issues. Everything else is 🐛.
- **✨ vs 🌐 / 🚀:** use 🌐 for language or locale support. 🚀 means deployment, not features.
- **⬆️ vs ⚡️:** a version bump is ⬆️ even if it makes things faster.
- **One emoji per commit.** Never stack emojis. For mixed changes, see Edge Cases.

### Step 4: Write the Message

- Imperative mood: "add", "fix", "remove", not "added" or "fixes"
- Keep the subject line under 72 characters including the emoji
- Lowercase start, no trailing period
- Add a scope in parentheses when the project's history uses scopes
- Add a body (separated by a blank line) only when the *why* is not obvious from the subject

### Step 5: Output

**Default:** give the commit message in a copyable code block, then one line explaining why that gitmoji was chosen. Do **not** execute `git commit`.

**Bare-answer requests:** sometimes the user asks for "the shortcode only", "just the gitmoji", or "nothing else". In that case, reply with exactly one token and nothing more: no code block, no backticks, no quotes, no message, no explanation.

- A shortcode is one unbroken string: a colon, the exact name from the table, and a colon. The name uses lowercase letters, digits and underscores, with no spaces anywhere, e.g. `:memo:`.
- Before replying, check that the token matches a table entry character for character.
- If the user asks for the emoji only, reply with the unicode emoji.

**Example output:**

```
🐛 (auth) prevent token refresh loop on expired sessions

Expired sessions triggered a refresh that failed validation and
re-triggered itself, crashing the app. A recursion guard now aborts
the cycle and returns a clean 401.
```

> **Why 🐛:** the change corrects incorrect runtime behavior. It is a bug fix, not urgent enough for 🚑️.

## Edge Cases

| Situation | How to Handle |
|-----------|---------------|
| Mixed changes (e.g. feature + refactor in one diff) | Pick the emoji for the *dominant* intent. Suggest splitting into separate commits if the concerns are unrelated. |
| Breaking change | Use 💥 `:boom:` as the intention and describe the break in the body |
| Revert | ⏪️ `:rewind:` with a subject referencing the reverted commit |
| Merge commit | 🔀 `:twisted_rightwards_arrows:` `merge branch '<name>' into <target>` |
| Initial commit | 🎉 `:tada:` `begin project` |
| Work in progress | 🚧 `:construction:` with a clear note of what remains |
| No matching emoji feels right | Re-run the decision order, then re-scan the [full reference](references/gitmoji-reference.md). If still nothing fits, fall back to the closest generic intent (✨, 🐛, or ♻️). |

## Quick Reference

```bash
# Get your staged diff to paste into Copilot
git diff --staged

# Check which emoji style the repo already uses
git log --oneline -10
```

See [`references/gitmoji-reference.md`](references/gitmoji-reference.md) for the complete official gitmoji list.
