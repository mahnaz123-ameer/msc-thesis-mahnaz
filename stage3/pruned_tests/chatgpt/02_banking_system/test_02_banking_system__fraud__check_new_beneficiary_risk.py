from fraud import check_new_beneficiary_risk
import asyncio
import inspect


def test_check_new_beneficiary_risk_case_1():
    result = check_new_beneficiary_risk(account_id='ACC001', beneficiary_id='BEN001', known_beneficiaries={'ACC001': []})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'








