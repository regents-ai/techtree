---
name: check
description: Check an agent Skill folder with Techtree's free Skill Check. Use when someone asks whether a Skill is well formed, whether it is ready to be tested, whether its measured result is still current after an edit, or whether a Skill actually helps their agent.
---

# Skill Check

A Skill is a folder with a `SKILL.md`. This check reads one and answers seven things: can
Techtree carry it as it is, which of its statements a task could check, is this computer
ready to test it, which model would be tested, is there a measured result and is it for
this version, could someone else re-run that result, and the one smallest next step.

It only reads. It changes no file, needs no account and sends nothing off this computer.
It needs `uv` (https://docs.astral.sh/uv/).

## Run it

1. Find the Skill folder the person means. If more than one fits, ask; never pick one for
   them.
2. Look beside the Skill for a Techtree comparison file, usually `comparison.json`. Use it
   only when the person confirms it belongs to this Skill.
3. Run the check and read the answer as data:

   ```bash
   uv run "${CLAUDE_PLUGIN_ROOT}/skill_check.py" <skill-folder> --json
   ```

   With a comparison file, add `--evidence <file>`.

Exit code 0 means the check ran, 1 means Techtree cannot carry the Skill as it is, and 2
means the folder or file could not be read (the reason is printed).

## Report it

Lead with `outcome` in one plain sentence, then `next.text`, then only the sections that
matter for this person.

This is a preliminary check. No Climb ran. To view a comparison, use the original
`comparison.json` saved by Forge. The check's JSON is only a report on the folder
and any comparison supplied. Report scores only when `evidence.state` is `current`.

- `refused`: name each entry in `skill.problems` and what to do about it.
- `untested`: there is no measured result. Say so. Never say a Skill helps, improves or
  works better without one.
- `stale`: the Skill changed after it was measured, so the old result is for a different
  version. Say that plainly, even when the old result was good.
- `improved`, `preserved`, `regressed`, `mixed`, `inconclusive`: give the figures from
  `evidence` (pairs graded, both mean rewards, the held-out part) and every sentence in
  `reproduce.not_established`, as written. Those sentences are the honest limits.

`claims` is a reading of the Skill's wording, not a judgment. Techtree writes the real
claims and tasks when a plan is made.

## Rules

- Do not edit the Skill unless the person asks.
- Do not run `next.command` on your own. Some next steps install software or start a run
  that spends model tokens; show the command and wait for a yes.
- Do not turn a missing or stale result into a positive claim.
