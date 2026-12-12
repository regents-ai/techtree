# Techtree Skill Check

This free check reads a Skill folder containing `SKILL.md`. It needs no account
or local Forge runner. It leaves the folder unchanged and runs no Climb.

## Run

You need [uv](https://docs.astral.sh/uv/). It downloads the script and any
missing dependencies. Quote paths that contain spaces.

```bash
uv run https://raw.githubusercontent.com/regents-ai/techtree/main/skill-check/skill_check.py ./my-skill
```

With a measured result from Techtree beside it:

```bash
uv run https://raw.githubusercontent.com/regents-ai/techtree/main/skill-check/skill_check.py ./my-skill --evidence ./comparison.json
```

Try it on the example in this folder, a public Skill and its real result:

```bash
uv run skill_check.py example/tdd --evidence example/comparison.json
```

The example Skill is `tdd` by Matt Pocock, under the MIT license kept inside its folder.

## Answers

| Section | Answer |
| --- | --- |
| Skill | Can Techtree carry this folder as it is: file kinds, sizes, hidden files, links, anything that looks like a key. Lists every problem, and gives the Skill's fingerprint when there is none. |
| Claims | The statements in `SKILL.md` that a task could check. A reading of the wording; Techtree writes the real claims and tasks when a plan is made. |
| Machine | Is this computer ready to run a test: uv, Docker, Hermes and Techtree's local runner. |
| Model | The model Hermes is set to use, and any local models running in Ollama or LM Studio. |
| Evidence | Is there a measured result, and is it for this exact version of the Skill. |
| Reproduce | Could someone else re-run that result, and the limits the result itself states. |
| Next | The one smallest useful step from here, with its command. |

## Evidence

A Techtree result records the fingerprint of the Skill it measured. Edit one character of
the Skill and the fingerprint changes, so the check reports the result as **Stale**: it was
earned by a different version. A good result for an older version is not a result for this
one.

The one-word outcome is `refused`, `untested`, `stale`, `improved`, `preserved`,
`regressed`, `mixed` or `inconclusive`.

In JSON, use `outcome` for the folder you checked. The `evidence` and
`reproduce` sections describe the supplied file. Only use its scores for this
folder when `evidence.state` is `current`.

If the result is stale, find a comparison for the current version or measure
it again when ready. If the check refuses a folder, fix the listed files and
check again. Keep the comparison outside the Skill folder so adding the
evidence itself does not change the fingerprint.

## Local runner

The stock `regents-cli` 2.0.2 can print help even when Forge is missing.
Look for `inspect-skill` in `regents techtree forge --help`. The
`regents-cli[techtree]` extra depends on `regents-techtree`, which is still
pending publication on PyPI. If the runner is missing, use `--json` without
`--ci` and find the `runner` entry in `machine.checks`. Its `fix` field gives
the pinned source install command. The [Hermes plugin](../plugin/README.md#skill-environments)
has its own CLI requirement.

## Result page

For completed runs, `regents techtree forge compare BASELINE_RUN_ID CANDIDATE_RUN_ID`
prints a **Record** directory. Open its `comparison.json` in the viewer or
pass it to `--evidence`. The check's `--json` report, a Hermes inspection and
the CLI's JSON response are different files. Only `--evidence` checks the
comparison against your current folder.

[`viewer/index.html`](viewer/index.html) is a single page that shows a result: the verdict,
both scores, the held-out tasks, every task, the limits and the fingerprints of what was
compared. It opens with the example already loaded. Drop your own `comparison.json` on
it; the file stays on your computer. It works offline and from a link, and
`index.html?src=<https address of a comparison.json>` opens with that result loaded.

The [hosted viewer](https://regents.sh/techtree/skill-check) accepts a public
raw HTTPS link from `raw.githubusercontent.com` or `gist.githubusercontent.com`.
For a shared link, put the URL-encoded address in `?src=`.

If the link fails, the hosted page may still show **Example** and its score.
The website fix is pending. Check the source before quoting any score.
Retry with the raw link or open the original file in the standalone viewer,
which clears the score on failure.

## GitHub

Run the check on every change to a Skill, and fail the job when the Skill has changed
since it was measured:

```yaml
name: Skill Check
on: [push, pull_request]
jobs:
  skill:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: regents-ai/techtree/skill-check@main
        with:
          skill: skills/my-skill
          evidence: skills/my-skill.comparison.json
```

| Input | Meaning |
| --- | --- |
| `skill` | Path to the Skill folder. |
| `evidence` | Path to its comparison file. Keep it outside the Skill folder, since a file inside the folder is part of the Skill. Leave out when there is none. |
| `fail-on` | Conditions that fail the job: `regressed`, `stale`, `missing`. Default `regressed,stale`. |

The job also fails when Techtree cannot carry the Skill. It writes the answers
to the job summary and sets two outputs, `outcome` and `fingerprint`. If an
input cannot be read, the step stops with an error in the log before writing
either output. Pin the step to a commit for repeatable checks.

## Claude Code

```text
/plugin install techtree-skill-check --marketplace regents-ai/techtree
```

Then ask Claude to check a Skill, or run `/techtree-skill-check:check`. Claude runs the same
check, reports it, and waits for your yes before any next step that installs software or
spends model tokens.

## Output

```text
skill_check.py SKILL [--evidence FILE] [--json] [--ci] [--fail-on LIST]
```

- `--json` prints one JSON document with the seven sections and the one-word `outcome`.
- `--ci` skips the Machine and Model checks. JSON marks both as `skipped`.
- `--fail-on` takes `regressed` for a current regression, `stale` for a changed
  Skill and `missing` when you omit evidence, comma-separated. A path to a
  missing or unreadable file always exits with code 2.

| Exit code | Meaning |
| --- | --- |
| 0 | The check ran. |
| 1 | Techtree cannot carry the Skill as it is. |
| 2 | The folder or the comparison file could not be read. |
| 3 | A `--fail-on` condition holds. |

## Privacy

The check reads the Skill folder and any comparison you name. Unless you use
`--ci`, it checks uv, Docker, Hermes and Forge, reads the configured Hermes
model and provider, and asks Ollama and LM Studio on `127.0.0.1` for model
names. The script does not upload the Skill.

## Limits

The check does not run a test. It tells you whether one can be run here, and whether a
result you already have still applies. To measure a Skill, see
[Run locally](https://regents.sh/techtree/docs/run-locally).
