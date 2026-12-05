from examination import has_room_conflict
import json
import pytest


def test_has_room_conflict_01_normal_example():
    result = has_room_conflict(exams={'EXA001': {'room': 'sample', 'date': '2026-01-15'}}, room='sample', date='2026-01-15', new_duration_mins=[])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_has_room_conflict_02_empty_exams():
    result = has_room_conflict(exams={}, room='sample', date='2026-01-15', new_duration_mins=[])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_has_room_conflict_03_none_input_exams():
    with pytest.raises(AttributeError):
        has_room_conflict(exams=None, room='sample', date='2026-01-15', new_duration_mins=[])

def test_has_room_conflict_04_unmatched_key_exams():
    with pytest.raises(TypeError):
        has_room_conflict(exams={'__edge__': 1}, room='sample', date='2026-01-15', new_duration_mins=[])

def test_has_room_conflict_05_empty_string_room():
    result = has_room_conflict(exams={'EXA001': {'room': 'sample', 'date': '2026-01-15'}}, room='', date='2026-01-15', new_duration_mins=[])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_has_room_conflict_06_missing_value_room():
    result = has_room_conflict(exams={'EXA001': {'room': 'sample', 'date': '2026-01-15'}}, room='__missing__', date='2026-01-15', new_duration_mins=[])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_has_room_conflict_07_none_input_room():
    result = has_room_conflict(exams={'EXA001': {'room': 'sample', 'date': '2026-01-15'}}, room=None, date='2026-01-15', new_duration_mins=[])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_has_room_conflict_08_alternate_value_room():
    result = has_room_conflict(exams={'EXA001': {'room': 'sample', 'date': '2026-01-15'}}, room='sample_edge', date='2026-01-15', new_duration_mins=[])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_has_room_conflict_09_empty_string_date():
    result = has_room_conflict(exams={'EXA001': {'room': 'sample', 'date': '2026-01-15'}}, room='sample', date='', new_duration_mins=[])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_has_room_conflict_10_missing_value_date():
    result = has_room_conflict(exams={'EXA001': {'room': 'sample', 'date': '2026-01-15'}}, room='sample', date='__missing__', new_duration_mins=[])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'
