from patient import is_patient_admitted
import asyncio
import inspect


def test_is_patient_admitted_case_1():
    result = is_patient_admitted(patients={'PAT001': {'admitted': 'sample'}}, patient_id='PAT001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_is_patient_admitted_case_2():
    result = is_patient_admitted(patients={}, patient_id='PAT001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_patient_admitted_case_3():
    result = is_patient_admitted(patients={'PAT001': {'admitted': 'sample'}}, patient_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_patient_admitted_case_4():
    result = is_patient_admitted(patients={'PAT001': {'admitted': 'sample'}}, patient_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
