"""Regression tests for `/techtree check` (`_slash_check`) defensive handling."""

from __future__ import annotations

import importlib
import importlib.util
import sys
import unittest
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import TYPE_CHECKING, Any

PACKAGE_NAME = "techtree_hermes"
PLUGIN_ROOT = Path(__file__).resolve().parents[1]

if TYPE_CHECKING:
    from ..host.commands import _slash_check, handle_slash_command
else:

    def _load_plugin_commands() -> Any:
        if PACKAGE_NAME not in sys.modules:
            spec = importlib.util.spec_from_file_location(
                PACKAGE_NAME,
                PLUGIN_ROOT / "__init__.py",
                submodule_search_locations=[str(PLUGIN_ROOT)],
            )
            if spec is None or spec.loader is None:
                raise ImportError(f"no plugin package at {PLUGIN_ROOT}")
            module = importlib.util.module_from_spec(spec)
            sys.modules[PACKAGE_NAME] = module
            try:
                spec.loader.exec_module(module)
            except BaseException:
                del sys.modules[PACKAGE_NAME]
                raise
        return importlib.import_module(f"{PACKAGE_NAME}.host.commands")

    _commands = _load_plugin_commands()
    _slash_check = _commands._slash_check
    handle_slash_command = _commands.handle_slash_command


ALL_INCLUDED = "All files were included. You can ask me to prepare a Climb."
OMITTED_FILES = (
    "A Climb needs the whole folder. Fix the omitted files below and "
    "check again. Forge can only use the files it kept."
)
FALLBACK_NEXT = (
    "Next: ask me to prepare this Skill for a Climb. "
    "A Climb takes it only when no file is left out."
)
PRELIMINARY_HEADER = "Preliminary inspection only. No Climb ran."


class _FakeBridge:
    def __init__(self, answer: Mapping[str, Any]) -> None:
        self._answer = dict(answer)
        self.calls: list[list[str]] = []

    def invoke(self, arguments: Sequence[str]) -> dict[str, Any]:
        self.calls.append(list(arguments))
        return dict(self._answer)


class _FakeServices:
    def __init__(self, answer: Mapping[str, Any]) -> None:
        self.bridge = _FakeBridge(answer)


class TestSlashCheck(unittest.TestCase):
    def test_missing_or_empty_record_and_entries_uses_neutral_fallback(self) -> None:
        payloads: list[tuple[str, dict[str, Any]]] = [
            ("empty_answer", {}),
            ("missing_record", {"report": "Scan finished."}),
            ("none_record", {"record": None, "report": "Scan finished."}),
            (
                "non_dict_record",
                {"record": "not-a-mapping", "report": "Scan finished."},
            ),
            ("missing_entries", {"record": {}, "report": "Scan finished."}),
            ("empty_entries", {"record": {"entries": []}, "report": "Scan finished."}),
            (
                "non_list_entries",
                {"record": {"entries": "invalid"}, "report": "Scan finished."},
            ),
        ]
        for label, payload in payloads:
            with self.subTest(case=label):
                out = _slash_check(_FakeServices(payload), ["./my-skill"])
                self.assertIn(PRELIMINARY_HEADER, out)
                self.assertIn(FALLBACK_NEXT, out)
                self.assertNotIn(ALL_INCLUDED, out)
                self.assertNotIn(OMITTED_FILES, out)
                if payload.get("report"):
                    self.assertIn("Scan finished.", out)

    def test_admitted_and_kept_entries_report_all_files_included(self) -> None:
        cases: list[tuple[str, dict[str, Any]]] = [
            (
                "admitted_only",
                {
                    "record": {"entries": [{"disposition": "admitted"}]},
                    "report": "1 file kept.",
                },
            ),
            (
                "kept_only",
                {
                    "record": {"entries": [{"disposition": "kept"}]},
                    "report": "1 file kept.",
                },
            ),
            (
                "mixed_admitted_and_kept_without_report",
                {
                    "record": {
                        "entries": [
                            {"disposition": "admitted"},
                            {"disposition": "kept"},
                        ]
                    },
                },
            ),
        ]
        for label, payload in cases:
            with self.subTest(case=label):
                out = _slash_check(_FakeServices(payload), ["./my-skill"])
                self.assertIn(PRELIMINARY_HEADER, out)
                self.assertIn(ALL_INCLUDED, out)
                self.assertNotIn(OMITTED_FILES, out)
                self.assertNotIn(FALLBACK_NEXT, out)

    def test_unsupported_skipped_and_missing_disposition_report_omitted(self) -> None:
        cases: list[tuple[str, list[Any]]] = [
            (
                "unsupported",
                [{"disposition": "admitted"}, {"disposition": "unsupported"}],
            ),
            (
                "skipped",
                [{"disposition": "kept"}, {"disposition": "skipped"}],
            ),
            (
                "missing_disposition_key",
                [{"disposition": "admitted"}, {}],
            ),
            (
                "unknown_disposition",
                [{"disposition": "rejected"}],
            ),
        ]
        for label, entries in cases:
            with self.subTest(case=label):
                payload = {"record": {"entries": entries}, "report": "1 omitted."}
                out = _slash_check(_FakeServices(payload), ["./my-skill"])
                self.assertIn(PRELIMINARY_HEADER, out)
                self.assertIn(OMITTED_FILES, out)
                self.assertNotIn(ALL_INCLUDED, out)
                self.assertIn("1 omitted.", out)

    def test_non_dict_entries_do_not_crash_and_are_treated_as_omitted(self) -> None:
        cases: list[tuple[str, list[Any]]] = [
            ("string_entry", ["unexpected"]),
            ("none_entry", [None]),
            ("mixed_valid_and_non_dict", [{"disposition": "admitted"}, 42]),
        ]
        for label, entries in cases:
            with self.subTest(case=label):
                payload = {"record": {"entries": entries}, "report": "Details."}
                out = _slash_check(_FakeServices(payload), ["./my-skill"])
                self.assertIn(PRELIMINARY_HEADER, out)
                self.assertIn(OMITTED_FILES, out)
                self.assertNotIn(ALL_INCLUDED, out)

    def test_truncated_and_handle_slash_command_end_to_end(self) -> None:
        truncated_report = _slash_check(
            _FakeServices({"truncated": True, "report": "Shortened report"}),
            ["./my-skill"],
        )
        self.assertEqual(truncated_report, "Shortened report")

        truncated_empty = _slash_check(
            _FakeServices({"truncated": True}), ["./my-skill"]
        )
        self.assertEqual(truncated_empty, "")

        services = _FakeServices(
            {
                "record": {
                    "entries": [
                        {"disposition": "kept"},
                        {"disposition": "skipped"},
                    ]
                },
                "report": "Skipped binary.bin",
            }
        )
        rendered = handle_slash_command("check ./skills/my-skill", services)
        self.assertEqual(
            services.bridge.calls, [["forge", "inspect-skill", "./skills/my-skill"]]
        )
        self.assertIn(PRELIMINARY_HEADER, rendered)
        self.assertIn(OMITTED_FILES, rendered)
        self.assertNotIn(ALL_INCLUDED, rendered)
        self.assertIn("Skipped binary.bin", rendered)

    def test_whitespace_quoted_check_path_returns_usage(self) -> None:
        services = _FakeServices({})
        out = handle_slash_command('check "   "', services)
        self.assertEqual(out, "Name the Skill to check: /techtree check <path>")
        self.assertEqual(services.bridge.calls, [])

        out_single = handle_slash_command("check '  '", services)
        self.assertEqual(out_single, "Name the Skill to check: /techtree check <path>")
        self.assertEqual(services.bridge.calls, [])


if __name__ == "__main__":
    unittest.main()
