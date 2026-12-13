# /// script
# requires-python = ">=3.12"
# dependencies = ["rich>=13.7"]
# ///
"""Skill Check: seven plain answers about an agent Skill before Techtree tests it.

    uv run skill_check.py ./my-skill [--evidence comparison.json] [--json] [--ci]

The answers, in order: can Techtree carry the folder as it is (Techtree's own scanner
rules, listing every problem instead of stopping at the first); which statements in
SKILL.md a task could check; can this computer run the tests; which model would be
tested; is there a result, and is it for this exact version; could someone else re-run
it; and the one next step.

It only reads. It writes no file, changes nothing, and sends no request anywhere except
127.0.0.1, where it asks Ollama and LM Studio which models they hold. With --ci it runs
no other program and sends no request at all.

Exit codes, first match wins: 2 the input cannot be read; 1 Techtree cannot carry the
Skill as it is; 3 a --fail-on condition holds; 0 otherwise.
"""

from __future__ import annotations

import argparse
import hashlib
import http.client
import json
import math
import os
import re
import shlex
import shutil
import stat
import subprocess
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from contextlib import nullcontext
from dataclasses import asdict, dataclass, field, fields, replace
from pathlib import Path
from typing import Any, Final

from rich.console import Console
from rich.table import Table
from rich.text import Text

RUNNER_INSTALL: Final = (
    'uv tool install --python 3.12 "regents-cli @ git+https://github.com/regents-ai/'
    'regents-cli@8aa8bc8db76365c88da00c527ea48c336e67175e" --with "regents-techtree @ '
    "git+https://github.com/regents-ai/regents-cli@8aa8bc8db76365c88da00c527ea48c336e67175e"
    '#subdirectory=packages/regents-techtree"'
)
REPORT_VERSION: Final = "techtree.skill-check.v1"
COMPARISON_VERSION: Final = "techtree.forge-comparison.v1alpha5"

# Techtree's own rules: regents_techtree.skills.scanner, skills.checks and constants.
MEDIA_TYPES: Final = {
    ".md": "text/markdown",
    ".txt": "text/plain",
    ".json": "application/json",
    ".yaml": "application/yaml",
    ".yml": "application/yaml",
    ".py": "text/x-python",
}
MAX_FILE_BYTES: Final = 131072
MAX_TOTAL_BYTES: Final = 262144
MAX_FILES: Final = 32
MAX_ENTRIES: Final = 4096
SKILL_NAME: Final = re.compile(r"[a-z][a-z0-9_-]*")
WORDS: Final = {
    "hidden": "is hidden, and Techtree never opens hidden files",
    "symlink": "is a link, and what a link points to depends on the machine",
    "special": "is not a regular file",
    "unreadable": "cannot be read",
    "file_type": "is a kind of file Techtree does not carry; only .md, .txt, .json, "
    ".yaml, .yml and .py text is",
    "not_text": "is not UTF-8 text",
    "too_large": f"is larger than the {MAX_FILE_BYTES} byte limit for one file",
    "case_collision": "differs from another path only by letter case",
    "path": "has a name Techtree cannot store (a space at either end, a backslash, "
    "or a colon second)",
}
SECRET_PATTERNS: Final = {
    "a private key block": r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----",
    "an API key (sk-)": r"(?<![A-Za-z0-9_-])sk-[A-Za-z0-9_-]{20,}",
    "a GitHub token (ghp_)": r"(?<![A-Za-z0-9_])ghp_[A-Za-z0-9]{36}",
    "a GitHub token (github_pat_)": r"(?<![A-Za-z0-9_])github_pat_[A-Za-z0-9_]{22,}",
    "an AWS access key": r"(?<![A-Za-z0-9])AKIA[0-9A-Z]{16}(?![A-Za-z0-9])",
    "a Slack token": r"(?<![A-Za-z0-9])xox[abprs]-[A-Za-z0-9-]{10,}",
    "a 32-byte hex value (a private key or a transaction hash)": (
        r"(?<![A-Za-z0-9])0x[0-9a-fA-F]{64}(?![A-Za-z0-9])"
    ),
}
FIXES: Final = {
    "hidden": "Move {path} out of the Skill folder; hidden files are never carried.",
    "symlink": "Replace the link {path} with the file itself, or remove it.",
    "special": "Move {path} out of the Skill folder.",
    "unreadable": "Make {path} readable, or move it out of the Skill folder.",
    "file_type": "Move {path} out of the Skill folder, or save it as .md or .txt text.",
    "not_text": "Save {path} as UTF-8 text, or move it out of the Skill folder.",
    "too_large": "Cut {path} below 131072 bytes, or split it into smaller files.",
    "case_collision": "Rename {path} so no two names differ only by letter case.",
    "path": "Rename {path} without spaces at either end, backslashes or colons.",
    "too_many_files": "Move files out until the Skill folder holds 32 or fewer.",
    "total_too_large": "Trim the Skill folder below 262144 bytes in total.",
    "name": "Rename the folder: lower-case letters, digits, - and _, letter first.",
    "secret": "Take the secret-looking text out of {path}; Skills become public.",
}

COMMAND_SECONDS: Final = 8.0
LOCAL_SECONDS: Final = 1.5
MACHINE: Final = {
    "uv": ["uv", "--version"],
    "docker": ["docker", "info", "--format", "{{.ServerVersion}}"],
    "hermes": ["hermes", "--version"],
    "runner": ["regents", "techtree", "forge", "--help"],
}
LABELS: Final = {
    "uv": "uv",
    "docker": "Docker engine",
    "hermes": "Hermes",
    "runner": "Techtree runner",
}
MACHINE_FIXES: Final[dict[str, tuple[str, str | None]]] = {
    "uv": ("Install uv.", None),
    "docker": ("Start Docker Desktop, or install Docker.", None),
    "hermes": ("Install Hermes Agent: https://hermes-agent.nousresearch.com", None),
    "runner": ("Install the Techtree runner.", RUNNER_INSTALL),
}
LOCAL_SERVERS: Final = [
    ("ollama", "Ollama", "http://127.0.0.1:11434/api/tags", "models", "name"),
    ("lmstudio", "LM Studio", "http://127.0.0.1:1234/v1/models", "data", "id"),
]
DIRECT: Final = urllib.request.build_opener(urllib.request.ProxyHandler({}))

RESULTS: Final = {
    "improved": "improved",
    "no_difference": "preserved",
    "regressed": "regressed",
    "mixed": "mixed",
    "inconclusive": "inconclusive",
}
COPIED: Final = [
    "verdict",
    "summary",
    "pairs_graded",
    "pairs_planned",
    "repetitions",
    "wins",
    "losses",
    "ties",
    "unresolved",
    "mean_delta",
    "created_at",
]
FAIL_ON: Final = ("regressed", "stale", "missing")

MARKERS: Final = re.compile(
    r"\b(must|always|never|do not|don['’]t|should|shouldn['’]t|ensure|only|before|"
    r"after|every|avoid|prefer|requires?|required)\b",
    re.IGNORECASE,
)
IMPERATIVE: Final = re.compile(
    r"(add|ask|call|check|confirm|create|keep|list|make|put|read|remove|return|run|"
    r"save|start|stop|test|use|write)\b",
    re.IGNORECASE,
)
LIST_ITEM: Final = re.compile(r"\s*(?:[-*+]|\d+[.)])\s+(.*)")
VERSION: Final = re.compile(r"\d+\.\d+(?:\.\d+)*")


class InputError(Exception):
    """The input cannot be read at all; the message is one plain sentence."""


@dataclass(frozen=True)
class Entry:
    """One entry under the Skill's folder; `data` is kept exactly when it is carried."""

    path: str
    size: int | None = None
    data: bytes | None = None
    media_type: str | None = None
    reason: str | None = None


@dataclass(frozen=True)
class SkillFile:
    path: str
    media_type: str
    size: int
    digest: str


@dataclass(frozen=True)
class Problem:
    path: str
    reason: str
    message: str


@dataclass(frozen=True)
class SkillReport:
    state: str
    path: str
    name: str
    fingerprint: str | None
    file_count: int
    total_bytes: int
    files: list[SkillFile]
    problems: list[Problem]
    notes: list[str]


@dataclass(frozen=True)
class Claim:
    line: int
    text: str


@dataclass(frozen=True)
class ClaimsReport:
    state: str
    count: int
    items: list[Claim]


@dataclass(frozen=True)
class Check:
    id: str
    state: str
    detail: str
    fix: str | None


@dataclass(frozen=True)
class MachineReport:
    state: str
    checks: list[Check]


@dataclass(frozen=True)
class HermesModel:
    model: str | None
    provider: str | None


@dataclass(frozen=True)
class LocalServer:
    id: str
    name: str
    running: bool
    count: int
    models: list[str]


@dataclass(frozen=True)
class ModelReport:
    state: str
    hermes: HermesModel
    local: list[LocalServer]


@dataclass(frozen=True)
class Part:
    verdict: str
    pairs_graded: int
    pairs_planned: int
    baseline_mean_reward: float | None
    candidate_mean_reward: float | None


@dataclass(frozen=True)
class EvidenceReport:
    state: str
    path: str | None = None
    result: str | None = None
    verdict: str | None = None
    summary: str | None = None
    measured_fingerprint: str | None = None
    pairs_graded: int | None = None
    pairs_planned: int | None = None
    repetitions: int | None = None
    wins: int | None = None
    losses: int | None = None
    ties: int | None = None
    unresolved: int | None = None
    baseline_mean_reward: float | None = None
    candidate_mean_reward: float | None = None
    mean_delta: float | None = None
    held_out: Part | None = None
    study: Part | None = None
    created_at: str | None = None


@dataclass(frozen=True)
class Tasks:
    collection_id: str
    collection_digest: str | None
    membership_digest: str | None
    version: int | None


@dataclass(frozen=True)
class ReproduceReport:
    state: str
    controlled: bool | None = None
    complete: bool | None = None
    violations: list[str] = field(default_factory=list)
    tasks: Tasks | None = None
    baseline_run_id: str | None = None
    candidate_run_id: str | None = None
    gaps: list[str] = field(default_factory=list)
    not_established: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class NextStep:
    text: str
    command: str | None


@dataclass(frozen=True)
class Report:
    schema_version: str
    outcome: str
    skill: SkillReport
    claims: ClaimsReport
    machine: MachineReport
    model: ModelReport
    evidence: EvidenceReport
    reproduce: ReproduceReport
    next: NextStep


# 1. Skill -------------------------------------------------------------------------------


def resolve_root(path: Path) -> Path:
    """The Skill's folder from the folder or its SKILL.md, as Techtree's scanner does."""
    if not path.exists() and not path.is_symlink():
        raise InputError(f"There is no file or folder at {path}.")
    if path.is_dir():
        root = path
    elif path.is_file():
        if path.name != "SKILL.md":
            raise InputError(
                f"{path.name} is not SKILL.md; give the folder or SKILL.md."
            )
        root = path.parent
    else:
        raise InputError(f"{path} is neither a folder nor a file.")
    if root.is_symlink():
        raise InputError(f"{root} is a link, and Techtree never follows one.")
    if not (root / "SKILL.md").is_file():
        raise InputError(f"{root} has no SKILL.md, so it is not a Skill.")
    return root


def listing(directory: Path) -> list[os.DirEntry[str]] | None:
    try:
        with os.scandir(directory) as found:
            return sorted(found, key=lambda child: child.name)
    except OSError:
        return None


def walk(root: Path, children: list[os.DirEntry[str]], entries: list[Entry]) -> bool:
    """Add every entry in the scanner's order; False past MAX_ENTRIES, where it stops."""
    for child in children:
        if len(entries) >= MAX_ENTRIES:
            return False
        path = Path(child.path)
        relative = path.relative_to(root).as_posix()
        if child.name.startswith("."):
            entries.append(Entry(relative, reason="hidden"))
        elif child.is_symlink():
            entries.append(Entry(relative, reason="symlink"))
        elif child.is_dir(follow_symlinks=False):
            nested = listing(path)
            if nested is None:
                entries.append(Entry(relative, reason="unreadable"))
            elif not walk(root, nested, entries):
                return False
        elif child.is_file(follow_symlinks=False):
            entries.append(read_file(path, relative))
        else:
            entries.append(Entry(relative, reason="special"))
    return True


def read_file(path: Path, relative: str) -> Entry:
    """Read one regular file without following a link; keep it when it can be carried."""
    try:
        descriptor = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    except OSError:
        return Entry(relative, reason="unreadable")
    with os.fdopen(descriptor, "rb") as handle:
        status = os.fstat(handle.fileno())
        if not stat.S_ISREG(status.st_mode):
            return Entry(relative, reason="special")
        media_type = MEDIA_TYPES.get(path.suffix.lower())
        if media_type is None:
            return Entry(relative, status.st_size, reason="file_type")
        if status.st_size > MAX_FILE_BYTES:
            return Entry(relative, status.st_size, reason="too_large")
        data = handle.read(MAX_FILE_BYTES + 1)
    if len(data) > MAX_FILE_BYTES:
        return Entry(relative, len(data), reason="too_large")
    if not is_text(data):
        return Entry(relative, len(data), reason="not_text")
    return Entry(relative, len(data), data, media_type)


def is_text(data: bytes) -> bool:
    if b"\x00" in data:
        return False
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        return False
    return True


def case_collisions(entries: list[Entry]) -> list[Entry]:
    """Paths that differ only by letter case cannot be carried."""
    folded = [entry.path.casefold() for entry in entries]
    return [
        replace(entry, data=None, reason="case_collision")
        if entry.reason is None and folded.count(entry.path.casefold()) > 1
        else entry
        for entry in entries
    ]


def digest(data: bytes) -> str:
    return f"sha256:{hashlib.sha256(data).hexdigest()}"


def fingerprint(files: list[SkillFile]) -> str:
    """The digest of the file list's canonical JSON, the files in walk order."""
    listed = [asdict(file) for file in files]
    canonical = json.dumps(
        listed, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    )
    return digest(canonical.encode())


def skill_problems(name: str, entries: list[Entry]) -> list[Problem]:
    """Every reason Techtree would refuse the folder, in the order its checks run."""
    problems = [
        Problem(entry.path, entry.reason, f"{entry.path} {WORDS[entry.reason]}.")
        for entry in entries
        if entry.reason is not None
    ]
    total = sum(entry.size or 0 for entry in entries)
    if len(entries) > MAX_FILES:
        message = (
            f"The folder holds {len(entries)} files; at most {MAX_FILES} are carried."
        )
        problems.append(Problem(".", "too_many_files", message))
    if total > MAX_TOTAL_BYTES:
        message = (
            f"The folder holds {total} bytes; at most {MAX_TOTAL_BYTES} are carried."
        )
        problems.append(Problem(".", "total_too_large", message))
    carried = [(entry.path, entry.data) for entry in entries if entry.data is not None]
    for path, _ in carried:
        if (
            any(part != part.strip() for part in path.split("/"))
            or path[1:2] == ":"
            or "\\" in path
        ):
            problems.append(Problem(path, "path", f"{path} {WORDS['path']}."))
    if SKILL_NAME.fullmatch(name) is None:
        message = (
            f"The folder name {name!r} is not lower-case letters, digits, - and _."
        )
        problems.append(Problem(".", "name", message))
    for path, data in carried:
        for kind, pattern in SECRET_PATTERNS.items():
            if re.search(pattern, data.decode()):
                message = f"{path} holds what looks like {kind}."
                problems.append(Problem(path, "secret", message))
    return problems


def split_front_matter(text: str) -> tuple[list[str], int]:
    """The front matter's lines, and the index of the first line after it."""
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        for index, line in enumerate(lines[1:], 1):
            if line.strip() == "---":
                return lines[1:index], index + 1
    return [], 0


def skill_notes(text: str | None) -> list[str]:
    if text is None:
        return []
    header, _ = split_front_matter(text)
    pairs = (line.partition(":") for line in header if not line[:1].isspace())
    keys = {key.strip() for key, _, value in pairs if value.strip()}
    missing = " or ".join(key for key in ("name", "description") if key not in keys)
    if not missing:
        return ["SKILL.md opens with a name and a description."]
    return [f"SKILL.md has no {missing} at the top; agents pick Skills by description."]


def check_skill(given: str) -> tuple[SkillReport, str | None]:
    """The Skill section, and SKILL.md's text when it can be carried."""
    root = resolve_root(Path(given).expanduser().absolute())
    children = listing(root)
    if children is None:
        raise InputError(f"The folder {root} cannot be read.")
    entries: list[Entry] = []
    if walk(root, children, entries):
        entries = case_collisions(entries)
        problems = skill_problems(root.name, entries)
    else:
        message = (
            f"The folder holds more than {MAX_ENTRIES} entries; it is not a Skill."
        )
        problems = [Problem(".", "too_many_files", message)]
    files = [
        SkillFile(
            entry.path, str(entry.media_type), len(entry.data), digest(entry.data)
        )
        for entry in entries
        if entry.data is not None
    ]
    data = next(
        (e.data for e in entries if e.path == "SKILL.md" and e.data is not None), None
    )
    text = None if data is None else data.decode()
    report = SkillReport(
        state="refused" if problems else "ready",
        path=given,
        name=root.name,
        fingerprint=None if problems else fingerprint(files),
        file_count=len(entries),
        total_bytes=sum(entry.size or 0 for entry in entries),
        files=files,
        problems=problems,
        notes=skill_notes(text),
    )
    return report, text


# 2. Claims ------------------------------------------------------------------------------


def body_lines(text: str) -> list[tuple[int, str]]:
    """SKILL.md's numbered lines without front matter, fenced code or bold markers."""
    _, start = split_front_matter(text)
    kept: list[tuple[int, str]] = []
    fence: str | None = None
    for number, line in enumerate(text.splitlines()[start:], start + 1):
        stripped = line.strip()
        if fence is None and stripped.startswith(("```", "~~~")):
            fence = stripped[:3]
        elif fence is not None:
            fence = None if stripped.startswith(fence) else fence
        else:
            kept.append((number, line.replace("**", "")))
    return kept


def statements(lines: list[tuple[int, str]]) -> list[tuple[int, str, bool]]:
    """Each list item whole and each prose sentence, as (line, text, is list item)."""
    blocks: list[tuple[int, list[str], bool]] = []
    current: list[str] | None = None
    for number, line in lines:
        stripped, item = line.strip(), LIST_ITEM.fullmatch(line)
        if not stripped or stripped.startswith(("#", "|", "<")):
            current = None
        elif item or current is None:
            current = [item.group(1) if item else stripped]
            blocks.append((number, current, item is not None))
        else:
            current.append(stripped)
    found: list[tuple[int, str, bool]] = []
    for start, block, is_item in blocks:
        text = "\n".join(block)
        offset = 0
        for piece in [text] if is_item else re.split(r"(?<=[.!?])\s+", text):
            index = text.index(piece, offset)
            offset = index + len(piece)
            found.append((start + text.count("\n", 0, index), piece, is_item))
    return found


def check_claims(text: str | None) -> ClaimsReport:
    items: list[Claim] = []
    for line, raw, is_item in statements(body_lines(text or "")):
        clean = " ".join(raw.split())
        if MARKERS.search(clean) or (is_item and IMPERATIVE.match(clean)):
            items.append(Claim(line, short(clean, 160)))
    state = "ok" if len(items) >= 3 else "thin" if items else "none"
    return ClaimsReport(state, len(items), items)


# 3. Machine and 4. Model ----------------------------------------------------------------


def run(argv: list[str]) -> str | None:
    """A program's output when it exits 0 within COMMAND_SECONDS; otherwise None."""
    try:
        done = subprocess.run(
            argv,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            stdin=subprocess.DEVNULL,
            timeout=COMMAND_SECONDS,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    return done.stdout if done.returncode == 0 else None


def version_in(output: str) -> str | None:
    """The version on the first line that shows one; other lines are noise."""
    for line in output.splitlines():
        if found := VERSION.search(line):
            return found.group()
    return None


def machine_check(check_id: str, output: str | None) -> Check:
    label = LABELS[check_id]
    # regents without its Techtree package still answers this help, with no commands in it.
    if check_id == "runner" and "inspect-skill" in (output or ""):
        return Check(check_id, "ok", label, None)
    version = None if output is None or check_id == "runner" else version_in(output)
    if version is not None:
        return Check(check_id, "ok", f"{label} {version}", None)
    answers = check_id != "runner" and shutil.which(MACHINE[check_id][0]) is not None
    text, command = MACHINE_FIXES[check_id]
    detail = f"{label} {'not answering' if answers else 'not found'}"
    return Check(check_id, "missing", detail, command or text)


def check_machine() -> MachineReport:
    with ThreadPoolExecutor() as pool:
        outputs = list(pool.map(run, MACHINE.values()))
    checks = [
        machine_check(key, out) for key, out in zip(MACHINE, outputs, strict=True)
    ]
    ready = all(check.state == "ok" for check in checks)
    return MachineReport("ready" if ready else "not_ready", checks)


def last_line(output: str | None) -> str | None:
    lines = [line.strip() for line in (output or "").splitlines() if line.strip()]
    return lines[-1] if lines else None


def local_server(
    server_id: str, name: str, url: str, key: str, label: str
) -> LocalServer:
    """Ask a model server on this computer which models it holds, never via a proxy."""
    try:
        with DIRECT.open(url, timeout=LOCAL_SECONDS) as response:
            payload = json.load(response)
        if not isinstance(payload, dict) or key not in payload:
            return LocalServer(server_id, name, False, 0, [])
        raw_items = payload[key]
        if raw_items is None:
            raw_items = []
        if not isinstance(raw_items, list):
            return LocalServer(server_id, name, False, 0, [])
        models = [str(item[label]) for item in raw_items]
    except (OSError, ValueError, KeyError, TypeError, http.client.HTTPException):
        return LocalServer(server_id, name, False, 0, [])
    return LocalServer(server_id, name, True, len(models), models[:5])


def check_model() -> ModelReport:
    keys = ("model.default", "model.provider")
    with ThreadPoolExecutor() as pool:
        settings = pool.map(run, [["hermes", "config", "get", key] for key in keys])
        servers = pool.map(lambda server: local_server(*server), LOCAL_SERVERS)
        model, provider = (last_line(output) for output in settings)
        hermes, local = HermesModel(model, provider), list(servers)
    if shutil.which("hermes") is None:
        return ModelReport("unknown", hermes, local)
    return ModelReport("set" if hermes.model else "not_set", hermes, local)


def skipped() -> tuple[MachineReport, ModelReport]:
    nothing = HermesModel(None, None)
    return MachineReport("skipped", []), ModelReport("skipped", nothing, [])


# 5. Evidence and 6. Reproduce -----------------------------------------------------------


def read_comparison(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise InputError(f"There is no comparison file at {path}.") from None
    except OSError:
        raise InputError(f"The comparison file {path} cannot be read.") from None
    except ValueError:
        raise InputError(f"{path} is not a JSON file.") from None
    if not isinstance(data, dict) or data.get("schema_version") != COMPARISON_VERSION:
        raise InputError(
            f"Use the comparison.json saved by Forge for --evidence. "
            f"{path} is not a measured comparison."
        )
    return data


TALLY_FIELDS: Final = ("wins", "losses", "ties", "unresolved")


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _is_nonneg_int(value: Any) -> bool:
    return _is_int(value) and value >= 0


def _is_text(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _validate_group(
    group: Any,
    baseline_reward: Any,
    candidate_reward: Any,
    given: str,
) -> None:
    if not isinstance(group, dict):
        raise InputError(f"{given} is missing parts of a comparison file.")
    if group["verdict"] not in RESULTS:
        raise InputError(f"{given} has an unknown verdict.")
    if not _is_nonneg_int(group["pairs_planned"]):
        raise InputError(f"{given} does not list the planned task pairs.")
    if (
        not _is_nonneg_int(group["pairs_graded"])
        or group["pairs_graded"] > group["pairs_planned"]
    ):
        raise InputError(f"{given} has an invalid score.")
    if any(not _is_nonneg_int(group[name]) for name in TALLY_FIELDS):
        raise InputError(f"{given} has an invalid tally.")
    if (
        group["wins"] + group["losses"] + group["ties"] != group["pairs_graded"]
        or group["pairs_graded"] + group["unresolved"] != group["pairs_planned"]
    ):
        raise InputError(f"{given} has inconsistent pair tallies.")
    for value in (baseline_reward, candidate_reward, group["mean_delta"]):
        if value is None and group["pairs_graded"] == 0:
            continue
        if type(value) not in (int, float) or not math.isfinite(value):
            raise InputError(f"{given} has an invalid score.")


def check_evidence(
    given: str, current: str | None
) -> tuple[EvidenceReport, ReproduceReport]:
    data = read_comparison(Path(given))
    try:
        if (
            not isinstance(data["pairs"], list)
            or not _is_nonneg_int(data["pairs_planned"])
            or len(data["pairs"]) != data["pairs_planned"]
            or any(
                not isinstance(pair, dict)
                or not _is_text(pair["task_id"])
                or pair["result"] not in ("win", "loss", "tie", "unresolved")
                for pair in data["pairs"]
            )
        ):
            raise InputError(f"{given} does not list the planned task pairs.")
        notes = data["not_established"]
        if not isinstance(notes, list) or not all(_is_text(note) for note in notes):
            raise InputError(f"{given} has invalid comparison notes.")
        candidate_skill = data["candidate_skill"]
        if not isinstance(candidate_skill, dict) or not _is_text(
            candidate_skill["digest"]
        ):
            raise InputError(f"{given} has an invalid measured Skill fingerprint.")
        if not _is_nonneg_int(data["repetitions"]):
            raise InputError(f"{given} has an invalid repetition count.")
        if not isinstance(data["complete"], bool):
            raise InputError(f"{given} has an invalid completion state.")
        if not _is_text(data["summary"]) or not _is_text(data["created_at"]):
            raise InputError(f"{given} is missing comparison summary details.")
        if not _is_text(data["baseline_run_id"]) or not _is_text(
            data["candidate_run_id"]
        ):
            raise InputError(f"{given} is missing run identifiers.")
        sides = data["comparability"]
        if (
            not isinstance(sides, dict)
            or not isinstance(sides["controlled"], bool)
            or not isinstance(sides["violations"], list)
            or not all(isinstance(v, str) for v in sides["violations"])
        ):
            raise InputError(f"{given} has invalid comparability details.")
        source = data["tasks_from"]
        if (
            not isinstance(source, dict)
            or not _is_text(source["collection_id"])
            or not (
                source["collection_digest"] is None
                or isinstance(source["collection_digest"], str)
            )
            or not (
                source["membership_digest"] is None
                or isinstance(source["membership_digest"], str)
            )
            or (
                source.get("version") is not None
                and not _is_nonneg_int(source.get("version"))
            )
        ):
            raise InputError(f"{given} has invalid task-set details.")
        _validate_group(
            data,
            data["baseline"]["mean_reward"],
            data["candidate"]["mean_reward"],
            given,
        )
        for group in (data["held_out"], data["study"]):
            if not isinstance(group, dict):
                raise InputError(f"{given} is missing parts of a comparison file.")
            _validate_group(
                group,
                group["baseline_mean_reward"],
                group["candidate_mean_reward"],
                given,
            )
        return evidence_report(data, given, current), reproduce_report(data)
    except (KeyError, TypeError, AttributeError, OverflowError):
        raise InputError(f"{given} is missing parts of a comparison file.") from None


def part(data: dict[str, Any]) -> Part:
    return Part(**{each.name: data[each.name] for each in fields(Part)})


def evidence_report(
    data: dict[str, Any], given: str, current: str | None
) -> EvidenceReport:
    measured = data["candidate_skill"]["digest"]
    state = "current" if measured == current else "stale"
    return EvidenceReport(
        state="unknown" if current is None else state,
        path=given,
        result=RESULTS[data["verdict"]],
        measured_fingerprint=measured,
        baseline_mean_reward=data["baseline"]["mean_reward"],
        candidate_mean_reward=data["candidate"]["mean_reward"],
        held_out=part(data["held_out"]),
        study=part(data["study"]),
        **{key: data[key] for key in COPIED},
    )


def reproduce_report(data: dict[str, Any]) -> ReproduceReport:
    sides, source = data["comparability"], data["tasks_from"]
    tasks = Tasks(
        source["collection_id"],
        source["collection_digest"],
        source["membership_digest"],
        source.get("version"),
    )
    gaps = []
    if not sides["controlled"] or sides["violations"]:
        gaps.append("The two sides were not set up alike.")
    if data["pairs_planned"] == 0:
        gaps.append("No task pairs were measured.")
    elif not data["complete"]:
        gaps.append(
            f"{data['unresolved']} of {data['pairs_planned']} pairs have no grade."
        )
    if not (tasks.collection_digest and tasks.membership_digest):
        gaps.append("The task set has no fingerprint.")
    return ReproduceReport(
        state="gaps" if gaps else "ready",
        controlled=sides["controlled"],
        complete=data["complete"],
        violations=list(sides["violations"]),
        tasks=tasks,
        baseline_run_id=data["baseline_run_id"],
        candidate_run_id=data["candidate_run_id"],
        gaps=gaps,
        not_established=list(data["not_established"]),
    )


# 7. Next --------------------------------------------------------------------------------


def forge_run(arm: str, collection: str, skill: str | None, tries: int = 1) -> str:
    command = (
        f"regents techtree forge run --arm {arm} --collection {shlex.quote(collection)}"
    )
    command += " --provider <provider> --model <model>"
    command += f" --skill {shlex.quote(skill)}" if skill else ""
    return command + (f" --repetitions {tries}" if tries > 1 else "")


def next_step(
    skill: SkillReport,
    machine: MachineReport,
    evidence: EvidenceReport,
    reproduce: ReproduceReport,
    ci: bool = False,
) -> NextStep:
    """The first step that applies, from fixing the folder to sharing the result."""
    if skill.problems:
        first = skill.problems[0]
        return NextStep(FIXES[first.reason].format(path=first.path), None)
    collection = reproduce.tasks.collection_id if reproduce.tasks else ""
    candidate = forge_run("candidate", collection, skill.path)
    inspect = f"regents techtree forge inspect-skill {shlex.quote(skill.path)}"
    missing = [check.id for check in machine.checks if check.state == "missing"]
    if evidence.state == "stale":
        return NextStep(
            "Measure this version, with the provider and model used before.", candidate
        )
    if evidence.state == "none" and ci:
        return NextStep(
            "Measure this Skill on a computer with Docker and Hermes, "
            "then pass comparison.json with --evidence.",
            None,
        )
    if evidence.state == "none" and missing:
        return NextStep(*MACHINE_FIXES[missing[0]])
    if evidence.state == "none":
        return NextStep("Inspect the Skill locally before planning a test.", inspect)
    if evidence.result == "inconclusive":
        baseline = forge_run("baseline", collection, None, 3)
        both = baseline + "\n" + forge_run("candidate", collection, skill.path, 3)
        return NextStep("Too few clear results; run both sides three times each.", both)
    if evidence.result == "regressed":
        return NextStep(
            "The Skill made results worse; revise it and measure again.", candidate
        )
    if evidence.result == "mixed":
        return NextStep(
            "Results went both ways; revise the Skill and measure again.", candidate
        )
    return NextStep("Open the original comparison.json to review the result.", None)


def outcome(skill: SkillReport, evidence: EvidenceReport) -> str:
    if skill.state == "refused":
        return "refused"
    if evidence.state == "none":
        return "untested"
    return "stale" if evidence.state == "stale" else str(evidence.result)


def exit_code(report: Report, fail_on: list[str]) -> int:
    if report.skill.state == "refused":
        return 1
    holds = {
        "regressed": report.outcome == "regressed",
        "stale": report.evidence.state == "stale",
        "missing": report.evidence.state == "none",
    }
    return 3 if any(holds[condition] for condition in fail_on) else 0


# Terminal -------------------------------------------------------------------------------

SHOWN: Final = {
    "ok": "Ready",
    "not_ready": "Missing",
    "unknown": "Missing",
    "not_set": "None",
}
GREEN: Final = {"Ready", "Set", "Current", "Improved", "Preserved"}
RED: Final = {"Refused", "Regressed"}


def shown(state: str) -> str:
    """The word people see for a state."""
    return SHOWN.get(state, state.capitalize())


def style(word: str) -> str:
    if word in GREEN or word in RED:
        return "green" if word in GREEN else "red"
    return "dim" if word == "None" else "yellow"


def short(text: str, width: int) -> str:
    text = " ".join(text.split())
    return text if len(text) <= width else text[: width - 1].rstrip() + "…"


def plural(count: int, word: str) -> str:
    return f"{count} {word}{'' if count == 1 else 's'}"


def score(value: float | None, sign: str = "") -> str:
    return "–" if value is None else f"{value:{sign}.2f}"


def skill_lines(skill: SkillReport) -> list[str]:
    if skill.fingerprint:
        size = (
            f"{skill.total_bytes / 1024:.1f} KB · fingerprint {skill.fingerprint[:19]}…"
        )
        lines = [f"{plural(skill.file_count, 'file')} · {size}"]
    else:
        lines = [problem.message for problem in skill.problems[:3]]
        lines += (
            [f"and {len(skill.problems) - 3} more"] if len(skill.problems) > 3 else []
        )
    return lines + skill.notes


def claims_lines(claims: ClaimsReport) -> list[str]:
    examples = [
        f"Line {claim.line}: {short(claim.text, 46)}" for claim in claims.items[:2]
    ]
    found = f"{plural(claims.count, 'statement')} a task could check"
    return [
        found,
        *examples,
        "Wording only; a Techtree plan writes real claims and tasks",
    ]


def machine_lines(machine: MachineReport) -> list[str]:
    lines = []
    for check in machine.checks:
        if check.state == "missing":
            lines += [f"✗ {check.detail}", f"  {MACHINE_FIXES[check.id][0]}"]
    ready = [check.detail for check in machine.checks if check.state == "ok"]
    return lines + (["✓ " + " · ".join(ready)] if ready else [])


def model_lines(model: ModelReport) -> list[str]:
    hermes = model.hermes
    if model.state == "set":
        lines = [f"Hermes uses {hermes.model}"]
        lines[0] += f" from {hermes.provider}" if hermes.provider else ""
    else:
        installed = model.state == "not_set"
        lines = ["Hermes has no default model" if installed else "Hermes not found"]
    for server in model.local:
        found = f"{plural(server.count, 'model')}, {', '.join(server.models[:3])}"
        lines.append(f"{server.name}: {found if server.running else 'not running'}")
    return [short(line, 58) for line in lines]


def evidence_lines(evidence: EvidenceReport) -> list[str]:
    if evidence.state == "none":
        return ["No measurement supplied. Use --evidence comparison.json."]
    if evidence.state == "stale":
        return ["The Skill changed since this comparison. No score for this version."]
    if evidence.state == "unknown":
        return ["The folder was refused. Its result could not be matched."]
    pairs = plural(evidence.pairs_planned or 0, "pair")
    without, with_skill = evidence.baseline_mean_reward, evidence.candidate_mean_reward
    lines = [
        f"{shown(str(evidence.result))}: won {evidence.wins}, lost {evidence.losses}, "
        + f"tied {evidence.ties} of {pairs}",
        f"Mean score {score(without)} without, {score(with_skill)} with "
        + f"({score(evidence.mean_delta, '+')})",
    ]
    if evidence.held_out is not None:
        held = evidence.held_out
        graded = f"{held.pairs_graded} of {held.pairs_planned} graded"
        lines.append(f"Held out: {RESULTS[held.verdict]}, {graded}")
    return [*lines, f"Measured {str(evidence.created_at)[:10]} on this version"]


def reproduce_lines(reproduce: ReproduceReport) -> list[str]:
    if reproduce.tasks is None:
        return ["Nothing to repeat yet"]
    lines = reproduce.gaps or ["Same setup on both sides, every pair graded"]
    version = (
        ""
        if reproduce.tasks.version is None
        else f", version {reproduce.tasks.version}"
    )
    lines = [*lines, f"Tasks: {reproduce.tasks.collection_id}{version}"]
    unproven = [item.partition(": ")[0] for item in reproduce.not_established]
    return lines + [short(f"Not proven: {item}", 58) for item in unproven]


def section(table: Table, title: str, state: str, lines: list[str]) -> None:
    """One row: the title, its coloured state word, and its lines, the first one plain."""
    word = shown(state)
    details = [
        Text(line, style="dim" if index else "") for index, line in enumerate(lines)
    ]
    table.add_row(
        Text(title, style="bold"),
        Text(word, style=style(word)),
        Text("\n").join(details),
    )


def render(console: Console, report: Report) -> None:
    skill, evidence = report.skill, report.evidence
    console.print(
        Text.assemble(
            ("Skill Check  ", "bold"),
            (skill.name, "bold cyan"),
            "  ",
            (skill.path, "dim"),
        )
    )
    console.print("Preliminary file check. No Climb ran.")
    console.print()
    table = Table.grid(padding=(0, 2))
    table.add_column(no_wrap=True)
    table.add_column(no_wrap=True)
    table.add_column()
    section(table, "Skill", skill.state, skill_lines(skill))
    section(table, "Claims", report.claims.state, claims_lines(report.claims))
    if report.machine.state != "skipped":
        section(table, "Machine", report.machine.state, machine_lines(report.machine))
        section(table, "Model", report.model.state, model_lines(report.model))
    matched = "unmatched" if evidence.state == "unknown" else evidence.state
    section(table, "Evidence", matched, evidence_lines(evidence))
    if evidence.state in {"stale", "unknown"}:
        section(table, "Reproduce", "skipped", ["No matching comparison to repeat."])
    else:
        repeat = report.reproduce
        section(table, "Reproduce", repeat.state, reproduce_lines(repeat))
    console.print(table)
    console.print()
    console.print(Text.assemble(("Next  ", "bold"), (report.next.text, "bold")))
    if report.next.command:
        console.print(Text(report.next.command, style="cyan"), soft_wrap=True)


# Command --------------------------------------------------------------------------------


def fail_on_list(value: str) -> list[str]:
    items = [item.strip() for item in value.split(",") if item.strip()]
    if not items or any(item not in FAIL_ON for item in items):
        raise argparse.ArgumentTypeError("use any of regressed, stale, missing")
    return items


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="skill_check.py",
        description="Seven plain answers about an agent Skill. Reads only; changes nothing.",
    )
    parser.add_argument(
        "skill", metavar="SKILL", help="a Skill folder, or its SKILL.md"
    )
    parser.add_argument("--evidence", metavar="FILE", help="a Techtree comparison file")
    parser.add_argument("--json", action="store_true", help="print one JSON document")
    parser.add_argument(
        "--fail-on",
        type=fail_on_list,
        default=[],
        metavar="LIST",
        help="exit 3 when any of these holds: regressed, stale, missing",
    )
    parser.add_argument(
        "--ci", action="store_true", help="skip the Machine and Model checks"
    )
    return parser.parse_args(argv)


def build_report(args: argparse.Namespace) -> Report:
    skill, text = check_skill(args.skill)
    evidence, reproduce = EvidenceReport("none"), ReproduceReport("none")
    if args.evidence:
        evidence, reproduce = check_evidence(args.evidence, skill.fingerprint)
    if args.ci:
        machine, model = skipped()
    else:
        with ThreadPoolExecutor() as pool:
            machine_job, model_job = (
                pool.submit(check_machine),
                pool.submit(check_model),
            )
            machine, model = machine_job.result(), model_job.result()
    return Report(
        schema_version=REPORT_VERSION,
        outcome=outcome(skill, evidence),
        skill=skill,
        claims=check_claims(text),
        machine=machine,
        model=model,
        evidence=evidence,
        reproduce=reproduce,
        next=next_step(skill, machine, evidence, reproduce, ci=args.ci),
    )


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    console = Console(highlight=False)
    try:
        with nullcontext() if args.json or args.ci else console.status("Checking"):
            report = build_report(args)
    except InputError as error:
        print(error, file=sys.stderr)
        return 2
    if args.json:
        sys.stdout.write(json.dumps(asdict(report), indent=2) + "\n")
    else:
        render(console, report)
    return exit_code(report, args.fail_on)


if __name__ == "__main__":
    sys.exit(main())
