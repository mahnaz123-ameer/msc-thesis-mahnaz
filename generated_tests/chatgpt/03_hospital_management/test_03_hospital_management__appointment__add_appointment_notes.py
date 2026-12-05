from appointment import add_appointment_notes
import asyncio
import inspect


def test_add_appointment_notes_case_1():
    result = add_appointment_notes(appointments={'APP001': {'notes': [1, 2, 3]}}, appt_id='APP001', notes=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_add_appointment_notes_case_2():
    result = add_appointment_notes(appointments={}, appt_id='APP001', notes=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_add_appointment_notes_case_3():
    result = add_appointment_notes(appointments={'APP001': {'notes': [1, 2, 3]}}, appt_id='', notes=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_add_appointment_notes_case_4():
    result = add_appointment_notes(appointments={'APP001': {'notes': [1, 2, 3]}}, appt_id='__missing__', notes=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_add_appointment_notes_case_5():
    result = add_appointment_notes(appointments={'APP001': {'notes': [1, 2, 3]}}, appt_id='APP001', notes=[1, 2, 3])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
