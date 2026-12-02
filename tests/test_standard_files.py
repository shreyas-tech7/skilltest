"""Standard files from the December 2026 cleanup, and the eval cases they point to."""

import json

import pytest
from helpers import ROOT

from skilltrial.lint import lint_all
from skilltrial.parse import load_skills

STANDARD = ["AGENTS.md", "CLAUDE.md", "README.md", "RUNBOOK.md", "SCOPE.md", ".env.example", ".gitignore",
            ".gitattributes", "evals/cases.jsonl"]


def _cases() -> list[dict]:
    return [json.loads(ln) for ln in (ROOT / "evals/cases.jsonl").read_text().splitlines() if ln.strip()]


def test_standard_files_exist():
    assert [f for f in STANDARD if not (ROOT / f).is_file()] == []


def test_claude_md_imports_agents_md():
    assert "@AGENTS.md" in (ROOT / "CLAUDE.md").read_text().splitlines()


def test_eval_cases_are_well_formed():
    cases = _cases()
    assert 5 <= len(cases) <= 10
    assert len({c["id"] for c in cases}) == len(cases)
    assert {c["kind"] for c in cases} == {"lint", "trigger"}


@pytest.mark.parametrize("case", [c for c in _cases() if c["kind"] == "lint"], ids=lambda c: c["id"])
def test_lint_eval_case(case):
    findings = lint_all(load_skills(ROOT / case["input"]["path"]))
    want = case["expected"]
    if want["rule"] is None:
        assert [f for f in findings if f.severity == "error"] == []
    else:
        assert (want["rule"], want["severity"]) in {(f.rule, f.severity) for f in findings}


@pytest.mark.parametrize("case", [c for c in _cases() if c["kind"] == "trigger"], ids=lambda c: c["id"])
def test_trigger_eval_case_matches_the_prompt_files(case):
    import yaml

    skill = case["expected"].get("skill") or case["expected"]["skill_not"]
    data = yaml.safe_load((ROOT / "examples/triggers" / f"{skill}.yaml").read_text())
    key = "should_trigger" if "skill" in case["expected"] else "should_not_trigger"
    assert case["input"]["prompt"] in data[key]
