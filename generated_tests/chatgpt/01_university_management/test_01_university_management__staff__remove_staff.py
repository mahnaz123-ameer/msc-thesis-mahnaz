from staff import remove_staff
import asyncio
import inspect


def test_remove_staff_case_1():
    result = remove_staff(staff={}, staff_id='STA001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_remove_staff_case_2():
    result = remove_staff(staff={}, staff_id='STA001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_remove_staff_case_3():
    result = remove_staff(staff={}, staff_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_remove_staff_case_4():
    result = remove_staff(staff={}, staff_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
