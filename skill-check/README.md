# Techtree Skill Check

A free check for an agent Skill (a folder with a `SKILL.md`). It reads the folder and
answers seven things in plain English. No account, nothing to install first, and it only
reads: it changes no file and sends nothing off your computer.

## Run

You need [uv](https://docs.astral.sh/uv/).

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

## Result page

The free check inspects files. It never runs a Climb. Its `--json` output
is a check report. For a score, open the original `comparison.json` saved by
`regents techtree forge compare`. The viewers display that comparison as
recorded. To see whether it still applies to your folder, use `--evidence`.

[`viewer/index.html`](viewer/index.html) is a single page that shows a result: the verdict,
both scores, the held-out tasks, every task, the limits and the fingerprints of what was
compared. It opens with the example already loaded. Drop your own `comparison.json` on
it; the file stays on your computer. It works offline and from a link, and
`index.html?src=<https address of a comparison.json>` opens with that result loaded.

The same result reads at <https://regents.sh/techtree/skill-check>. Add
`?src=<address>` for a `comparison.json` kept on GitHub (`raw.githubusercontent.com` or
`gist.githubusercontent.com`) to share a link that opens with that result.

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

The job also fails when Techtree cannot carry the Skill. It writes the answers to the job
summary and sets two outputs, `outcome` and `fingerprint`. It does not run a test: tests
need Docker, an agent and a model, and stay on a computer you choose. Pin the step to a
commit instead of `main` when you want the same check every time.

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
- `--ci` leaves out Machine and Model, for a build server.
- `--fail-on` takes `regressed` for a current regression, `stale` for a changed
  Skill and `missing` for absent evidence, comma-separated.

| Exit code | Meaning |
| --- | --- |
| 0 | The check ran. |
| 1 | Techtree cannot carry the Skill as it is. |
| 2 | The folder or the comparison file could not be read. |
| 3 | A `--fail-on` condition holds. |

## Privacy

The check opens the Skill folder and the comparison file you name, asks uv, Docker, Hermes
and the Techtree runner for their versions, and asks `127.0.0.1` whether Ollama or LM Studio
is running. It makes no other request and writes nothing.

## Limits

The check does not run a test. It tells you whether one can be run here, and whether a
result you already have still applies. To measure a Skill, see
[Run locally](https://regents.sh/techtree/docs/run-locally).
