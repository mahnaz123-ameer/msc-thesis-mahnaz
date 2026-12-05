from doctor import add_rating
import json
import pytest


def test_add_rating_01_normal_example():
    result = add_rating(doctors={'DOC001': {'rating': []}}, doctor_id='DOC001', rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_rating_02_empty_doctors():
    result = add_rating(doctors={}, doctor_id='DOC001', rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_rating_03_none_input_doctors():
    with pytest.raises(TypeError):
        add_rating(doctors=None, doctor_id='DOC001', rating=4.5)

def test_add_rating_04_unmatched_key_doctors():
    result = add_rating(doctors={'__edge__': 1}, doctor_id='DOC001', rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_rating_05_empty_string_doctor_id():
    result = add_rating(doctors={'DOC001': {'rating': []}}, doctor_id='', rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_rating_06_missing_value_doctor_id():
    result = add_rating(doctors={'DOC001': {'rating': []}}, doctor_id='__missing__', rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_rating_07_none_input_doctor_id():
    result = add_rating(doctors={'DOC001': {'rating': []}}, doctor_id=None, rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_rating_08_alternate_value_doctor_id():
    result = add_rating(doctors={'DOC001': {'rating': []}}, doctor_id='DOC001_edge', rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_rating_09_zero_rating():
    result = add_rating(doctors={'DOC001': {'rating': []}}, doctor_id='DOC001', rating=0)
    assert type(result).__name__ == 'tuple'

def test_add_rating_10_one_rating():
    result = add_rating(doctors={'DOC001': {'rating': []}}, doctor_id='DOC001', rating=1)
    assert type(result).__name__ == 'tuple'
