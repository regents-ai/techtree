# /// script
# requires-python = ">=3.12"
# dependencies = ["rich>=13.7"]
# ///
"""Post-release regression tests for Skill Check CLI and standalone viewer."""

from __future__ import annotations

import contextlib
import copy
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any

SKILL_CHECK_DIR = Path(__file__).resolve().parent
if str(SKILL_CHECK_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_CHECK_DIR))

import skill_check  # noqa: E402

EXAMPLE_SKILL = SKILL_CHECK_DIR / "example" / "tdd"
EXAMPLE_COMPARISON = SKILL_CHECK_DIR / "example" / "comparison.json"
VIEWER_HTML = SKILL_CHECK_DIR / "viewer" / "index.html"


def _run_cli(argv: list[str]) -> tuple[int, str, str]:
    stdout = io.StringIO()
    stderr = io.StringIO()
    with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
        rc = skill_check.main(argv)
    return rc, stdout.getvalue(), stderr.getvalue()


class TestSkillCheckCiGuidance(unittest.TestCase):
    def test_ci_without_evidence_returns_null_next_command(self) -> None:
        rc, out, err = _run_cli([str(EXAMPLE_SKILL), "--ci", "--json"])
        self.assertEqual(rc, 0, msg=err)
        report = json.loads(out)
        self.assertEqual(report["outcome"], "untested")
        self.assertEqual(report["machine"]["state"], "skipped")
        self.assertEqual(report["model"]["state"], "skipped")
        self.assertEqual(report["evidence"]["state"], "none")
        self.assertIsNone(report["next"]["command"])
        self.assertIn("--evidence", report["next"]["text"])
        self.assertNotIn("inspect-skill", out)

    def test_ci_without_evidence_fail_on_missing_exits_3_with_null_command(
        self,
    ) -> None:
        rc, out, err = _run_cli(
            [str(EXAMPLE_SKILL), "--ci", "--json", "--fail-on", "missing"]
        )
        self.assertEqual(rc, 3, msg=err)
        report = json.loads(out)
        self.assertIsNone(report["next"]["command"])
        self.assertNotIn("inspect-skill", out)

    def test_next_step_ci_gate_vs_local_machine_ready(self) -> None:
        skill, _ = skill_check.check_skill(str(EXAMPLE_SKILL))
        machine, _ = skill_check.skipped()
        evidence = skill_check.EvidenceReport("none")
        reproduce = skill_check.ReproduceReport("none")

        ci_next = skill_check.next_step(skill, machine, evidence, reproduce, ci=True)
        self.assertIsNone(ci_next.command)
        self.assertIn("--evidence", ci_next.text)

        local_ready_next = skill_check.next_step(
            skill,
            skill_check.MachineReport("ready", []),
            evidence,
            reproduce,
            ci=False,
        )
        self.assertIsNotNone(local_ready_next.command)
        self.assertIn("inspect-skill", str(local_ready_next.command))


class TestSkillCheckBoolValidation(unittest.TestCase):
    def setUp(self) -> None:
        self.base_comparison: dict[str, Any] = json.loads(
            EXAMPLE_COMPARISON.read_text(encoding="utf-8")
        )
        self.example_fingerprint: str = self.base_comparison["candidate_skill"][
            "digest"
        ]

    def _assert_rejected(self, payload: dict[str, Any], label: str) -> None:
        with tempfile.TemporaryDirectory() as td:
            evidence_path = Path(td) / "comparison.json"
            evidence_path.write_text(json.dumps(payload), encoding="utf-8")

            with (
                self.subTest(case=label, layer="check_evidence"),
                self.assertRaises(skill_check.InputError),
            ):
                skill_check.check_evidence(str(evidence_path), self.example_fingerprint)

            with self.subTest(case=label, layer="cli"):
                rc, out, err = _run_cli(
                    [
                        str(EXAMPLE_SKILL),
                        "--evidence",
                        str(evidence_path),
                        "--ci",
                        "--json",
                    ]
                )
                self.assertEqual(rc, 2, msg=f"expected exit 2, got {rc}; out={out!r}")
                self.assertEqual(out, "")
                self.assertTrue(err.strip())

    def test_valid_example_comparison_passes_in_ci_mode(self) -> None:
        rc, out, err = _run_cli(
            [
                str(EXAMPLE_SKILL),
                "--evidence",
                str(EXAMPLE_COMPARISON),
                "--ci",
                "--json",
            ]
        )
        self.assertEqual(rc, 0, msg=err)
        report = json.loads(out)
        self.assertEqual(report["outcome"], "improved")
        self.assertEqual(report["evidence"]["state"], "current")

    def test_bool_pairs_planned_and_pairs_graded_rejected_all_scopes(self) -> None:
        # Top-level pairs_planned: align len(pairs) with True==1 / False==0 so only
        # strict bool rejection catches it.
        top_planned_true = copy.deepcopy(self.base_comparison)
        top_planned_true["pairs"] = top_planned_true["pairs"][:1]
        top_planned_true["pairs_planned"] = True
        self._assert_rejected(top_planned_true, "top.pairs_planned=True")

        top_planned_false = copy.deepcopy(self.base_comparison)
        top_planned_false["pairs"] = []
        top_planned_false["pairs_planned"] = False
        self._assert_rejected(top_planned_false, "top.pairs_planned=False")

        # Top-level pairs_graded (including False with None rewards, where False == 0
        # previously bypassed the finite-number guard).
        for value in (True, False):
            mutated = copy.deepcopy(self.base_comparison)
            mutated["pairs_graded"] = value
            self._assert_rejected(mutated, f"top.pairs_graded={value}")

        top_graded_false_null = copy.deepcopy(self.base_comparison)
        top_graded_false_null["pairs_graded"] = False
        top_graded_false_null["baseline"]["mean_reward"] = None
        top_graded_false_null["candidate"]["mean_reward"] = None
        top_graded_false_null["mean_delta"] = None
        self._assert_rejected(
            top_graded_false_null, "top.pairs_graded=False+null_scores"
        )

        # held_out and study scopes for both pairs_planned and pairs_graded
        for scope in ("held_out", "study"):
            for field in ("pairs_planned", "pairs_graded"):
                for value in (True, False):
                    mutated = copy.deepcopy(self.base_comparison)
                    mutated[scope][field] = value
                    self._assert_rejected(mutated, f"{scope}.{field}={value}")

            false_null = copy.deepcopy(self.base_comparison)
            false_null[scope]["pairs_graded"] = False
            false_null[scope]["baseline_mean_reward"] = None
            false_null[scope]["candidate_mean_reward"] = None
            false_null[scope]["mean_delta"] = None
            self._assert_rejected(false_null, f"{scope}.pairs_graded=False+null_scores")

    def test_non_dict_pair_entry_rejected(self) -> None:
        mutated = copy.deepcopy(self.base_comparison)
        mutated["pairs"] = ["not-a-dict"]
        mutated["pairs_planned"] = 1
        self._assert_rejected(mutated, "pairs[0]=str")

    def test_pairs_graded_exceeding_pairs_planned_rejected_all_scopes(self) -> None:
        top = copy.deepcopy(self.base_comparison)
        top["pairs_graded"] = top["pairs_planned"] + 1
        top["wins"] += 1
        self._assert_rejected(top, "top.pairs_graded>pairs_planned")

        for scope in ("held_out", "study"):
            mutated = copy.deepcopy(self.base_comparison)
            mutated[scope]["pairs_graded"] = mutated[scope]["pairs_planned"] + 1
            mutated[scope]["wins"] += 1
            self._assert_rejected(mutated, f"{scope}.pairs_graded>pairs_planned")

    def test_negative_pair_counts_rejected_all_scopes(self) -> None:
        for field in ("pairs_planned", "pairs_graded"):
            top = copy.deepcopy(self.base_comparison)
            top[field] = -1
            self._assert_rejected(top, f"top.{field}=-1")

            for scope in ("held_out", "study"):
                mutated = copy.deepcopy(self.base_comparison)
                mutated[scope][field] = -1
                self._assert_rejected(mutated, f"{scope}.{field}=-1")

    def test_invalid_tally_types_and_sums_rejected_all_scopes(self) -> None:
        bad_values: list[tuple[str, Any]] = [
            ("bool_true", True),
            ("bool_false", False),
            ("neg", -1),
            ("str", "1"),
            ("float_int", 1.0),
            ("float_frac", 1.5),
            ("none", None),
        ]
        # Sneaky bool-as-int equality cases: in EXAMPLE_COMPARISON,
        # held_out.wins == 1 (True) and held_out.losses == 0 (False), so arithmetic
        # sums still match unless bools are rejected before summing.
        for scope in (None, "held_out", "study"):
            prefix = "top" if scope is None else scope
            for field in ("wins", "losses", "ties", "unresolved"):
                for label, bad in bad_values:
                    mutated = copy.deepcopy(self.base_comparison)
                    target = mutated if scope is None else mutated[scope]
                    target[field] = bad
                    self._assert_rejected(mutated, f"{prefix}.{field}={label}")

            bad_graded_sum = copy.deepcopy(self.base_comparison)
            target = bad_graded_sum if scope is None else bad_graded_sum[scope]
            target["wins"] += 1
            self._assert_rejected(bad_graded_sum, f"{prefix}.graded_sum_mismatch")

            bad_planned_sum = copy.deepcopy(self.base_comparison)
            target = bad_planned_sum if scope is None else bad_planned_sum[scope]
            target["unresolved"] += 1
            self._assert_rejected(bad_planned_sum, f"{prefix}.planned_sum_mismatch")

    def test_invalid_repetitions_rejected(self) -> None:
        # EXAMPLE_COMPARISON has repetitions == 1, so True checks strict bool guard.
        for label, bad in (
            ("bool_true", True),
            ("bool_false", False),
            ("neg", -1),
            ("str", "1"),
            ("float_int", 1.0),
            ("float_frac", 1.5),
            ("none", None),
        ):
            mutated = copy.deepcopy(self.base_comparison)
            mutated["repetitions"] = bad
            self._assert_rejected(mutated, f"repetitions={label}")

    def test_invalid_candidate_skill_digest_rejected(self) -> None:
        for label, bad in (
            ("empty", ""),
            ("whitespace", "   "),
            ("none", None),
            ("int", 123),
            ("bool", True),
            ("list", ["sha256:abc"]),
        ):
            mutated = copy.deepcopy(self.base_comparison)
            mutated["candidate_skill"]["digest"] = bad
            self._assert_rejected(mutated, f"candidate_skill.digest={label}")

        missing_digest = copy.deepcopy(self.base_comparison)
        del missing_digest["candidate_skill"]["digest"]
        self._assert_rejected(missing_digest, "candidate_skill.digest=missing")

        for label, bad_skill in (("none", None), ("str", "tdd"), ("list", [])):
            mutated = copy.deepcopy(self.base_comparison)
            mutated["candidate_skill"] = bad_skill
            self._assert_rejected(mutated, f"candidate_skill={label}")

    def test_valid_zero_graded_comparison_accepted(self) -> None:
        zero_graded = copy.deepcopy(self.base_comparison)
        zero_graded["pairs"] = [
            {
                **pair,
                "result": "unresolved",
                "baseline_reward": None,
                "candidate_reward": None,
                "delta": None,
            }
            for pair in zero_graded["pairs"][:2]
        ]
        zero_graded["pairs_planned"] = 2
        zero_graded["pairs_graded"] = 0
        zero_graded["wins"] = 0
        zero_graded["losses"] = 0
        zero_graded["ties"] = 0
        zero_graded["unresolved"] = 2
        zero_graded["complete"] = False
        zero_graded["verdict"] = "inconclusive"
        zero_graded["baseline"]["mean_reward"] = None
        zero_graded["candidate"]["mean_reward"] = None
        zero_graded["mean_delta"] = None
        for scope in ("held_out", "study"):
            zero_graded[scope]["pairs_planned"] = 1
            zero_graded[scope]["pairs_graded"] = 0
            zero_graded[scope]["wins"] = 0
            zero_graded[scope]["losses"] = 0
            zero_graded[scope]["ties"] = 0
            zero_graded[scope]["unresolved"] = 1
            zero_graded[scope]["complete"] = False
            zero_graded[scope]["verdict"] = "inconclusive"
            zero_graded[scope]["baseline_mean_reward"] = None
            zero_graded[scope]["candidate_mean_reward"] = None
            zero_graded[scope]["mean_delta"] = None

        with tempfile.TemporaryDirectory() as td:
            evidence_path = Path(td) / "comparison.json"
            evidence_path.write_text(json.dumps(zero_graded), encoding="utf-8")
            evidence, reproduce = skill_check.check_evidence(
                str(evidence_path), self.example_fingerprint
            )
            self.assertEqual(evidence.state, "current")
            self.assertEqual(evidence.pairs_planned, 2)
            self.assertEqual(evidence.pairs_graded, 0)
            self.assertEqual(evidence.unresolved, 2)
            self.assertEqual(reproduce.state, "gaps")

            rc, out, err = _run_cli(
                [
                    str(EXAMPLE_SKILL),
                    "--evidence",
                    str(evidence_path),
                    "--ci",
                    "--json",
                ]
            )
            self.assertEqual(rc, 0, msg=err)
            report = json.loads(out)
            self.assertEqual(report["outcome"], "inconclusive")
            self.assertEqual(report["evidence"]["pairs_graded"], 0)


class TestSkillCheckViewer(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.node = shutil.which("node")
        if not cls.node:
            raise unittest.SkipTest("node is required to execute viewer scripts")
        html = VIEWER_HTML.read_text(encoding="utf-8")
        logic_match = re.search(
            r'<script id="logic">\s*(.*?)\s*</script>', html, re.DOTALL
        )
        ui_match = re.search(
            r'<script id="logic">.*?</script>\s*<script>\s*(.*?)\s*</script>',
            html,
            re.DOTALL,
        )
        if not logic_match or not ui_match:
            raise AssertionError("viewer/index.html is missing expected script blocks")
        cls.logic_js = logic_match.group(1)
        cls.ui_js = ui_match.group(1)

    def _run_viewer_harness(self, assertions_js: str) -> dict[str, Any]:
        assert self.node is not None
        runner = r"""
const fs = require("node:fs");
const vm = require("node:vm");

const payload = JSON.parse(fs.readFileSync(0, "utf8"));

class FakeElement {
  constructor(tag) {
    this.tagName = String(tag).toUpperCase();
    this.className = "";
    this.textContent = "";
    this.hidden = false;
    this.children = [];
    this.attributes = {};
    this.listeners = {};
    this.style = {};
    this.files = [];
    this.value = "";
    this.offsetWidth = 0;
    this.classList = {
      _set: new Set(),
      add(c) { this._set.add(c); },
      remove(c) { this._set.delete(c); },
      contains(c) { return this._set.has(c); },
    };
  }
  append(...nodes) {
    for (const n of nodes) this.children.push(n);
  }
  replaceChildren(...nodes) {
    this.children = [...nodes];
  }
  setAttribute(k, v) {
    this.attributes[k] = String(v);
  }
  getAttribute(k) {
    return Object.prototype.hasOwnProperty.call(this.attributes, k)
      ? this.attributes[k]
      : null;
  }
  removeAttribute(k) {
    delete this.attributes[k];
  }
  addEventListener(type, fn) {
    (this.listeners[type] ||= []).push(fn);
  }
  click() {
    for (const fn of this.listeners.click || []) fn({});
  }
}

const byIdMap = new Map();
const exampleEl = new FakeElement("script");
exampleEl.textContent = payload.exampleJson;
byIdMap.set("example", exampleEl);

const docListeners = {};
const document = {
  title: "Skill Check | Techtree",
  getElementById(id) {
    if (!byIdMap.has(id)) byIdMap.set(id, new FakeElement("div"));
    return byIdMap.get(id);
  },
  createElement(tag) {
    return new FakeElement(tag);
  },
  addEventListener(type, fn) {
    (docListeners[type] ||= []).push(fn);
  },
};

const fetchCalls = [];
let fetchImpl = async (url) => ({
  ok: true,
  text: async () => payload.exampleJson,
});

const sandbox = {
  URL,
  URLSearchParams,
  AbortController,
  Intl,
  Date,
  Math,
  Number,
  Object,
  Array,
  Map,
  Set,
  Promise,
  Error,
  setTimeout,
  clearTimeout,
  document,
  location: { search: "" },
  navigator: { clipboard: { writeText: async () => {} } },
  fetch: async (url, opts) => {
    fetchCalls.push({ url: String(url), opts });
    return fetchImpl(url, opts);
  },
  __setFetchImpl: (fn) => { fetchImpl = fn; },
  __fetchCalls: fetchCalls,
  __byId: (id) => document.getElementById(id),
};
vm.createContext(sandbox);
vm.runInContext(payload.logicJs, sandbox, { filename: "viewer-logic.js" });
vm.runInContext(payload.uiJs, sandbox, { filename: "viewer-ui.js" });

(async () => {
  const result = await vm.runInContext(
    `(async () => {\n${payload.assertionsJs}\n})()`,
    sandbox,
    { filename: "viewer-test.js" },
  );
  process.stdout.write(JSON.stringify(result));
})().catch((err) => {
  process.stderr.write(String(err && err.stack ? err.stack : err) + "\n");
  process.exit(1);
});
"""
        proc = subprocess.run(
            [self.node, "-e", runner],
            input=json.dumps(
                {
                    "logicJs": self.logic_js,
                    "uiJs": self.ui_js,
                    "exampleJson": EXAMPLE_COMPARISON.read_text(encoding="utf-8"),
                    "assertionsJs": assertions_js,
                }
            ),
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr)
        return json.loads(proc.stdout)

    def test_read_link_accepts_https_and_rejects_non_https_or_invalid(self) -> None:
        res = self._run_viewer_harness(
            r"""
const validRaw = "https://raw.githubusercontent.com/org/repo/main/comparison.json?raw=1";
const validParsed = readLink(validRaw);
const upperParsed = readLink("HTTPS://Example.ORG/path/result.json");
const rejected = [
  "http://example.org/comparison.json",
  "javascript:alert(1)",
  "data:application/json,{}",
  "file:///etc/passwd",
  "not a url",
  "",
].map((u) => [u, readLink(u)]);

return {
  validHostname: validParsed ? validParsed.hostname : null,
  validHref: validParsed ? validParsed.href : null,
  upperHostname: upperParsed ? upperParsed.hostname : null,
  upperHref: upperParsed ? upperParsed.href : null,
  rejected,
};
"""
        )
        self.assertEqual(res["validHostname"], "raw.githubusercontent.com")
        self.assertEqual(
            res["validHref"],
            "https://raw.githubusercontent.com/org/repo/main/comparison.json?raw=1",
        )
        self.assertEqual(res["upperHostname"], "example.org")
        self.assertEqual(res["upperHref"], "https://example.org/path/result.json")
        for url, parsed in res["rejected"]:
            with self.subTest(url=url):
                self.assertIsNone(parsed)

    def test_open_link_renders_hostname_label_full_href_and_rejects_invalid(
        self,
    ) -> None:
        res = self._run_viewer_harness(
            r"""
const target = "https://raw.githubusercontent.com/org/repo/main/comparison.json?v=1";
await openLink(target);
const sourceEl = __byId("source");
const linkEl = sourceEl.children[0];
const copyEl = sourceEl.children[1];
const validSnapshot = {
  fetchCount: __fetchCalls.length,
  tag: linkEl.tagName,
  className: linkEl.className,
  label: linkEl.textContent,
  href: linkEl.href,
  title: linkEl.getAttribute("title"),
  target: linkEl.target,
  rel: linkEl.rel,
  copyTag: copyEl.tagName,
  copyType: copyEl.type,
  copyAria: copyEl.getAttribute("aria-label"),
  resultHidden: __byId("result").hidden,
};

// Now reject http:, javascript:, and invalid URLs without calling fetch,
// and confirm an invalid link aborts any in-flight request.
let pendingAborted = false;
__setFetchImpl((_url, opts) => new Promise((_resolve, _reject) => {
  opts.signal.addEventListener("abort", () => { pendingAborted = true; });
}));
const inFlight = openLink("https://example.org/slow.json");
const beforeRejectFetches = __fetchCalls.length;
const invalidResults = [];
for (const bad of ["http://example.org/c.json", "javascript:alert(1)", "://bad"]) {
  const ret = openLink(bad);
  const noticeBox = __byId("notices").children[0];
  invalidResults.push({
    bad,
    returnedUndefined: ret === undefined,
    fetchDelta: __fetchCalls.length - beforeRejectFetches,
    resultHidden: __byId("result").hidden,
    title: document.title,
    noticeText: noticeBox.children[0].textContent,
    noticeChildCount: noticeBox.children.length,
  });
}
void inFlight;

return { validSnapshot, invalidResults, pendingAborted };
"""
        )
        snap = res["validSnapshot"]
        self.assertEqual(snap["fetchCount"], 1)
        self.assertEqual(snap["tag"], "A")
        self.assertEqual(snap["className"], "source__link")
        self.assertEqual(snap["label"], "raw.githubusercontent.com")
        self.assertEqual(
            snap["href"],
            "https://raw.githubusercontent.com/org/repo/main/comparison.json?v=1",
        )
        self.assertEqual(snap["title"], snap["href"])
        self.assertEqual(snap["target"], "_blank")
        self.assertEqual(snap["rel"], "noopener noreferrer")
        self.assertEqual(snap["copyTag"], "BUTTON")
        self.assertEqual(snap["copyType"], "button")
        self.assertEqual(snap["copyAria"], "Copy source URL")
        self.assertFalse(snap["resultHidden"])

        self.assertTrue(res["pendingAborted"])
        for item in res["invalidResults"]:
            with self.subTest(bad=item["bad"]):
                self.assertTrue(item["returnedUndefined"])
                self.assertEqual(item["fetchDelta"], 0)
                self.assertTrue(item["resultHidden"])
                self.assertEqual(item["title"], "Skill Check | Techtree")
                self.assertIn("HTTPS", item["noticeText"])
                self.assertEqual(item["noticeChildCount"], 1)

    def test_notify_cancel_button_sets_type_button(self) -> None:
        res = self._run_viewer_harness(
            r"""
let cancelled = 0;
notify("Opening raw.githubusercontent.com…", () => { cancelled += 1; });
const withCancel = __byId("notices").children[0];
const cancelBtn = withCancel.children[1];
cancelBtn.click();

notify("Plain notice");
const withoutCancel = __byId("notices").children[0];

return {
  text: withCancel.children[0].textContent,
  btnTag: cancelBtn.tagName,
  btnType: cancelBtn.type,
  btnText: cancelBtn.textContent,
  cancelled,
  withoutCancelChildren: withoutCancel.children.length,
};
"""
        )
        self.assertEqual(res["text"], "Opening raw.githubusercontent.com…")
        self.assertEqual(res["btnTag"], "BUTTON")
        self.assertEqual(res["btnType"], "button")
        self.assertEqual(res["btnText"], "Cancel")
        self.assertEqual(res["cancelled"], 1)
        self.assertEqual(res["withoutCancelChildren"], 1)

    def test_problem_with_rejects_malformed_counts_tallies_repetitions_and_digest(
        self,
    ) -> None:
        res = self._run_viewer_harness(
            r"""
const base = JSON.parse(EXAMPLE);
const clone = (fn) => {
  const copy = JSON.parse(JSON.stringify(base));
  fn(copy);
  return copy;
};

const validBaseline = problemWith(base);

const zeroGraded = clone((d) => {
  d.pairs = d.pairs.slice(0, 2).map((p) => ({
    ...p,
    result: "unresolved",
    baseline_reward: null,
    candidate_reward: null,
    delta: null,
  }));
  d.pairs_planned = 2;
  d.pairs_graded = 0;
  d.wins = 0;
  d.losses = 0;
  d.ties = 0;
  d.unresolved = 2;
  d.complete = false;
  d.verdict = "inconclusive";
  d.baseline.mean_reward = null;
  d.candidate.mean_reward = null;
  d.mean_delta = null;
  for (const part of [d.held_out, d.study]) {
    part.pairs_planned = 1;
    part.pairs_graded = 0;
    part.wins = 0;
    part.losses = 0;
    part.ties = 0;
    part.unresolved = 1;
    part.complete = false;
    part.verdict = "inconclusive";
    part.baseline_mean_reward = null;
    part.candidate_mean_reward = null;
    part.mean_delta = null;
  }
});
const validZeroGraded = problemWith(zeroGraded);

const invalidCases = [
  ["top.pairs_graded=-1", clone((d) => { d.pairs_graded = -1; })],
  ["top.pairs_graded=999", clone((d) => { d.pairs_graded = 999; d.wins = 996; })],
  ["top.pairs_planned=-1", clone((d) => { d.pairs_planned = -1; })],
  ["top.pairs_graded=1.5", clone((d) => { d.pairs_graded = 1.5; })],
  ["top.pairs_graded=true", clone((d) => { d.pairs_graded = true; })],
  ["top.pairs_graded=str", clone((d) => { d.pairs_graded = "6"; })],
  ["held_out.pairs_graded=-1", clone((d) => { d.held_out.pairs_graded = -1; })],
  ["held_out.pairs_graded=999", clone((d) => { d.held_out.pairs_graded = 999; d.held_out.wins = 997; })],
  ["held_out.pairs_planned=-1", clone((d) => { d.held_out.pairs_planned = -1; })],
  ["study.pairs_graded=4>3", clone((d) => { d.study.pairs_graded = 4; d.study.wins = 3; })],
  ["study.pairs_planned=1.5", clone((d) => { d.study.pairs_planned = 1.5; })],
  ["top.wins=-1", clone((d) => { d.wins = -1; })],
  ["top.wins=true", clone((d) => { d.wins = true; })],
  ["top.ties=str", clone((d) => { d.ties = "3"; })],
  ["top.unresolved=1.5", clone((d) => { d.unresolved = 1.5; })],
  ["top.graded_sum_mismatch", clone((d) => { d.wins += 1; })],
  ["top.planned_sum_mismatch", clone((d) => { d.unresolved += 1; })],
  ["held_out.wins=true", clone((d) => { d.held_out.wins = true; })],
  ["held_out.losses=false", clone((d) => { d.held_out.losses = false; })],
  ["held_out.graded_sum_mismatch", clone((d) => { d.held_out.ties += 1; })],
  ["study.planned_sum_mismatch", clone((d) => { d.study.unresolved += 1; })],
  ["repetitions=-1", clone((d) => { d.repetitions = -1; })],
  ["repetitions=true", clone((d) => { d.repetitions = true; })],
  ["repetitions=1.5", clone((d) => { d.repetitions = 1.5; })],
  ["repetitions=str", clone((d) => { d.repetitions = "1"; })],
  ["repetitions=null", clone((d) => { d.repetitions = null; })],
  ["digest=empty", clone((d) => { d.candidate_skill.digest = ""; })],
  ["digest=whitespace", clone((d) => { d.candidate_skill.digest = "   "; })],
  ["digest=number", clone((d) => { d.candidate_skill.digest = 123; })],
  ["candidate_skill=null", clone((d) => { d.candidate_skill = null; })],
  ["baseline=null", clone((d) => { d.baseline = null; })],
  ["held_out=null", clone((d) => { d.held_out = null; })],
  ["study=array", clone((d) => { d.study = []; })],
  ["pair=str", clone((d) => { d.pairs = ["bad"]; d.pairs_planned = 1; d.pairs_graded = 1; d.wins = 1; d.losses = 0; d.ties = 0; d.unresolved = 0; })],
];

const results = invalidCases.map(([label, payload]) => {
  const parsed = readResult(JSON.stringify(payload));
  return {
    label,
    problem: problemWith(payload),
    hasResult: Object.prototype.hasOwnProperty.call(parsed, "result"),
    parsedProblem: parsed.problem ?? null,
  };
});

// Verify openResult hides resultView and reports MISSING_PARTS for malformed JSON.
await showExample();
const shownBefore = __byId("result").hidden;
const badPayload = clone((d) => { d.pairs_graded = 999; });
await openResult("bad.json", async () => JSON.stringify(badPayload));
const hiddenAfter = __byId("result").hidden;
const noticeAfter = __byId("notices").children[0].children[0].textContent;

return {
  validBaseline,
  validZeroGraded,
  missingPartsConst: MISSING_PARTS,
  results,
  shownBefore,
  hiddenAfter,
  noticeAfter,
};
"""
        )
        self.assertIsNone(res["validBaseline"])
        self.assertIsNone(res["validZeroGraded"])
        for item in res["results"]:
            with self.subTest(case=item["label"]):
                self.assertEqual(item["problem"], res["missingPartsConst"])
                self.assertFalse(item["hasResult"])
                self.assertEqual(item["parsedProblem"], res["missingPartsConst"])
        self.assertFalse(res["shownBefore"])
        self.assertTrue(res["hiddenAfter"])
        self.assertEqual(res["noticeAfter"], res["missingPartsConst"])


if __name__ == "__main__":
    unittest.main()
