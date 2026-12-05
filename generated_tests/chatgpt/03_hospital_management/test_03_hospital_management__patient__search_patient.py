from patient import search_patient
import asyncio
import inspect


def test_search_patient_case_1():
    result = search_patient(patients={}, patient_id='PAT001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_search_patient_case_2():
    result = search_patient(patients={'__sample__': 1}, patient_id='PAT001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_search_patient_case_3():
    result = search_patient(patients={}, patient_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_search_patient_case_4():
    result = search_patient(patients={}, patient_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
