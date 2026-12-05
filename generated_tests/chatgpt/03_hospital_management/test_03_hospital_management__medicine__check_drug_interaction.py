from medicine import check_drug_interaction
import asyncio
import inspect


def test_check_drug_interaction_case_1():
    result = check_drug_interaction(drug_1='sample', drug_2='sample', interaction_db=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_drug_interaction_case_2():
    result = check_drug_interaction(drug_1='', drug_2='sample', interaction_db=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_drug_interaction_case_3():
    result = check_drug_interaction(drug_1='__missing__', drug_2='sample', interaction_db=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_drug_interaction_case_4():
    result = check_drug_interaction(drug_1='sample', drug_2='', interaction_db=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_check_drug_interaction_case_5():
    result = check_drug_interaction(drug_1='sample', drug_2='__missing__', interaction_db=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
