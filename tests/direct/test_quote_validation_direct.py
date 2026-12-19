"""Official GenLayer direct mode quote validation test.

Run with genlayer-test installed:
    pytest tests/direct/test_quote_validation_direct.py -v
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]


def test_exact_quote_accepted_and_invented_quote_rejected_by_validator(
    direct_vm, direct_deploy, direct_alice
):
    contract = direct_deploy(str(ROOT / "prediction_resolution_oracle.py"))
    direct_vm.sender = direct_alice
    direct_vm.mock_web(r".*example\.com/a.*", {"status": 200, "body": 'under 2 hours 10 minutes'})
    direct_vm.mock_web(r".*example\.com/b.*", {"status": 200, "body": '2 hours 7 minutes'})
    direct_vm.mock_llm(r".*", json.dumps({'outcome': 'YES', 'confidence': 95, 'reasoning': 'ok', 'criteria_quote': 'under 2 hours 10 minutes', 'outcome_quote': '2 hours 7 minutes'}))

    contract.resolve_market(*['Marathon', 'under?', 'https://example.com/a', 'https://example.com/b'])
    assert contract.get_count() == 1

    invented = dict({'outcome': 'YES', 'confidence': 95, 'reasoning': 'ok', 'criteria_quote': 'under 2 hours 10 minutes', 'outcome_quote': '2 hours 7 minutes'})
    invented["criteria_quote"] = "invented quote not on page"
    assert direct_vm.run_validator(leader_result=invented) is False
    padded = dict({'outcome': 'YES', 'confidence': 95, 'reasoning': 'ok', 'criteria_quote': 'under 2 hours 10 minutes', 'outcome_quote': '2 hours 7 minutes'})
    padded["criteria_quote"] = " " + padded["criteria_quote"] + "\n"
    assert direct_vm.run_validator(leader_result=padded) is False
    assert direct_vm.run_validator(leader_result=dict({'outcome': 'YES', 'confidence': 95, 'reasoning': 'ok', 'criteria_quote': 'under 2 hours 10 minutes', 'outcome_quote': '2 hours 7 minutes'})) is True
