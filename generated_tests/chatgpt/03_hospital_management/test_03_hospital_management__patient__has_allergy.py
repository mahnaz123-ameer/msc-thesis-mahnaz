from patient import has_allergy
import asyncio
import inspect


def test_has_allergy_case_1():
    result = has_allergy(patients={'PAT001': {'allergies': []}}, patient_id='PAT001', substance='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_has_allergy_case_2():
    result = has_allergy(patients={}, patient_id='PAT001', substance='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_has_allergy_case_3():
    result = has_allergy(patients={'PAT001': {'allergies': []}}, patient_id='', substance='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_has_allergy_case_4():
    result = has_allergy(patients={'PAT001': {'allergies': []}}, patient_id='__missing__', substance='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_has_allergy_case_5():
    result = has_allergy(patients={'PAT001': {'allergies': []}}, patient_id='PAT001', substance='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
