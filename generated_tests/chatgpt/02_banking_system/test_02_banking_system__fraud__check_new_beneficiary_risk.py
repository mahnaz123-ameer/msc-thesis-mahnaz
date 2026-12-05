from fraud import check_new_beneficiary_risk
import asyncio
import inspect


def test_check_new_beneficiary_risk_case_1():
    result = check_new_beneficiary_risk(account_id='ACC001', beneficiary_id='BEN001', known_beneficiaries={'ACC001': []})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_new_beneficiary_risk_case_2():
    result = check_new_beneficiary_risk(account_id='', beneficiary_id='BEN001', known_beneficiaries={'ACC001': []})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_new_beneficiary_risk_case_3():
    result = check_new_beneficiary_risk(account_id='__missing__', beneficiary_id='BEN001', known_beneficiaries={'ACC001': []})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_new_beneficiary_risk_case_4():
    result = check_new_beneficiary_risk(account_id='ACC001', beneficiary_id='', known_beneficiaries={'ACC001': []})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_new_beneficiary_risk_case_5():
    result = check_new_beneficiary_risk(account_id='ACC001', beneficiary_id='__missing__', known_beneficiaries={'ACC001': []})
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
