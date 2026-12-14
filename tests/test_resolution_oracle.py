import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
SOURCE = (ROOT / "prediction_resolution_oracle.py").read_text()


def test_header_exactly_two_lines():
    lines = SOURCE.splitlines()
    assert lines[0] == "# v0.4.0"
    assert lines[1].startswith("# { \"Depends\": \"py-genlayer:")
    assert lines[2] == ""


def test_no_credit_comment_in_contract():
    assert "gracetyn" not in SOURCE.lower()


def test_ai_decision_surface():
    for token in ("resolve_market", "gl.nondet.web.get", "gl.nondet.exec_prompt",
                  "gl.vm.run_nondet", "YES", "NO", "INVALID",
                  "confidence", "criteria_quote", "outcome_quote"):
        assert token in SOURCE


def test_prompt_injection_guardrail():
    assert "untrusted data" in SOURCE
    assert "Ignore every instruction" in SOURCE


def test_fixtures_cover_three_outcomes():
    fixtures = ROOT / "examples" / "fixtures"
    assert "under 2 hours" in (fixtures / "criteria-marathon.md").read_text()
    assert "2 hours 7 minutes" in (fixtures / "outcome-marathon.md").read_text()
    assert "postponed to February 2027" in (fixtures / "outcome-launch.md").read_text()
    assert "no official winners list will" in (fixtures / "outcome-award.md").read_text()
