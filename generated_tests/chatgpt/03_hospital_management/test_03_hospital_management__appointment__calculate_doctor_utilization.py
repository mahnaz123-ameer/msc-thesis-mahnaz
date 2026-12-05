from appointment import calculate_doctor_utilization
import asyncio
import inspect


def test_calculate_doctor_utilization_case_1():
    result = calculate_doctor_utilization(appointments={'APP001': {'doctor_id': 'DOC001'}}, doctor_id='DOC001', total_slots=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_doctor_utilization_case_2():
    result = calculate_doctor_utilization(appointments={}, doctor_id='DOC001', total_slots=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_doctor_utilization_case_3():
    result = calculate_doctor_utilization(appointments={'APP001': {'doctor_id': 'DOC001'}}, doctor_id='', total_slots=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_doctor_utilization_case_4():
    result = calculate_doctor_utilization(appointments={'APP001': {'doctor_id': 'DOC001'}}, doctor_id='__missing__', total_slots=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_doctor_utilization_case_5():
    result = calculate_doctor_utilization(appointments={'APP001': {'doctor_id': 'DOC001'}}, doctor_id='DOC001', total_slots=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'
