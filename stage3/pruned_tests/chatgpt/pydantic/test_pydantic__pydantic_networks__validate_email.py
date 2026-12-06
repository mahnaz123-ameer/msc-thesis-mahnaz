from pydantic.networks import validate_email
import pytest


def test_validate_email_01_baseline_example():
    result = validate_email(value='foobar@example.com')
    assert type(result).__name__ == 'tuple'

def test_validate_email_02_example_value():
    with pytest.raises(Exception):
        validate_email(value='hello')

def test_validate_email_03_string_edge_value():
    with pytest.raises(Exception):
        validate_email(value='')

def test_validate_email_04_string_edge_value():
    with pytest.raises(TypeError):
        validate_email(value=None)

def test_validate_email_05_string_edge_value():
    with pytest.raises(Exception):
        validate_email(value='x')

def test_validate_email_06_string_edge_value():
    with pytest.raises(Exception):
        validate_email(value='test')

def test_validate_email_07_string_edge_value():
    with pytest.raises(Exception):
        validate_email(value='__missing__')

def test_validate_email_08_string_edge_value():
    with pytest.raises(Exception):
        validate_email(value='/')

def test_validate_email_09_string_edge_value():
    with pytest.raises(Exception):
        validate_email(value='0')

def test_validate_email_10_string_edge_value():
    with pytest.raises(Exception):
        validate_email(value='https://example.com')

def test_validate_email_11_string_edge_value():
    with pytest.raises(Exception):
        validate_email(value='aaaaaaaaaaaaaaaaaaaa')

def test_validate_email_12_string_edge_value():
    with pytest.raises(Exception):
        validate_email(value='invalid')
