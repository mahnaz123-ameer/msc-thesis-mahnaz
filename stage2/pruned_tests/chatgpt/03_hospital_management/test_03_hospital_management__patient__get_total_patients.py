from patient import get_total_patients
import asyncio
import inspect


def test_get_total_patients_case_1():
    result = get_total_patients(patients=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_total_patients_case_2():
    result = get_total_patients(patients=[1, 2, 3])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_total_patients_case_3():
    result = get_total_patients(patients=['a', 'b'])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_get_total_patients_case_4():
    result = get_total_patients(patients=[1])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
