from doctor import increment_patients_seen
import asyncio
import inspect


def test_increment_patients_seen_case_1():
    result = increment_patients_seen(doctors={'DOC001': {'patients_seen': 11}}, doctor_id='DOC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_increment_patients_seen_case_2():
    result = increment_patients_seen(doctors={}, doctor_id='DOC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_increment_patients_seen_case_3():
    result = increment_patients_seen(doctors={'DOC001': {'patients_seen': 11}}, doctor_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_increment_patients_seen_case_4():
    result = increment_patients_seen(doctors={'DOC001': {'patients_seen': 11}}, doctor_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
