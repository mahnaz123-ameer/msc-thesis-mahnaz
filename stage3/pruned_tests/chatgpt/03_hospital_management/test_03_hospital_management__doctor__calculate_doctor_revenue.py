from doctor import calculate_doctor_revenue
import asyncio
import inspect


def test_calculate_doctor_revenue_case_1():
    result = calculate_doctor_revenue(doctors={'DOC001': {'consultation_fee': 50}}, doctor_id='DOC001', patients_seen=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_doctor_revenue_case_2():
    result = calculate_doctor_revenue(doctors={}, doctor_id='DOC001', patients_seen=10)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'






