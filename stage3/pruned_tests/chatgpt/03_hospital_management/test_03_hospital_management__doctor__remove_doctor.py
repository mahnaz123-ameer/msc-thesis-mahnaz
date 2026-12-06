from doctor import remove_doctor
import asyncio
import inspect


def test_remove_doctor_case_1():
    result = remove_doctor(doctors={}, doctor_id='DOC001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'






