from fastapi.encoders import jsonable_encoder
import pytest


def test_jsonable_encoder_01_baseline_example():
    result = jsonable_encoder(obj={'name': 'Firulais', 'owner': {'name': 'Foo'}})
    assert type(result).__name__ == 'dict'

def test_jsonable_encoder_02_any_type_edge_obj():
    result = jsonable_encoder(obj=None)
    assert type(result).__name__ == 'NoneType'

def test_jsonable_encoder_03_any_type_edge_obj():
    result = jsonable_encoder(obj='')
    assert type(result).__name__ == 'str'

def test_jsonable_encoder_04_any_type_edge_obj():
    result = jsonable_encoder(obj=0)
    assert type(result).__name__ == 'int'

def test_jsonable_encoder_05_any_type_edge_obj():
    result = jsonable_encoder(obj=1)
    assert type(result).__name__ == 'int'

def test_jsonable_encoder_06_any_type_edge_obj():
    result = jsonable_encoder(obj=-1)
    assert type(result).__name__ == 'int'

def test_jsonable_encoder_07_any_type_edge_obj():
    result = jsonable_encoder(obj=0.5)
    assert type(result).__name__ == 'float'

def test_jsonable_encoder_08_any_type_edge_obj():
    result = jsonable_encoder(obj='x')
    assert type(result).__name__ == 'str'

def test_jsonable_encoder_09_any_type_edge_obj():
    result = jsonable_encoder(obj='1')
    assert type(result).__name__ == 'str'

def test_jsonable_encoder_10_any_type_edge_obj():
    result = jsonable_encoder(obj=[])
    assert type(result).__name__ == 'list'

def test_jsonable_encoder_11_any_type_edge_obj():
    result = jsonable_encoder(obj=[1])
    assert type(result).__name__ == 'list'

def test_jsonable_encoder_12_any_type_edge_obj():
    result = jsonable_encoder(obj=[1, 2])
    assert type(result).__name__ == 'list'

def test_jsonable_encoder_13_any_type_edge_obj():
    result = jsonable_encoder(obj={})
    assert type(result).__name__ == 'dict'

def test_jsonable_encoder_14_any_type_edge_obj():
    result = jsonable_encoder(obj={'x': 1})
    assert type(result).__name__ == 'dict'

def test_jsonable_encoder_15_any_type_edge_obj():
    result = jsonable_encoder(obj={'items': []})
    assert type(result).__name__ == 'dict'

def test_jsonable_encoder_16_from_the_library_s_tests_inclu():
    result = jsonable_encoder(obj={'name': 'Firulais', 'owner': {'name': 'Foo'}}, include=['name'])
    assert type(result).__name__ == 'dict'

def test_jsonable_encoder_17_from_the_library_s_tests_inclu():
    result = jsonable_encoder(obj={'name': 'Firulais', 'owner': {'name': 'Foo'}}, include=[])
    assert type(result).__name__ == 'dict'

def test_jsonable_encoder_18_from_the_library_s_tests_inclu():
    result = jsonable_encoder(obj={'name': 'Firulais', 'owner': {'name': 'Foo'}}, include={})
    assert type(result).__name__ == 'dict'

def test_jsonable_encoder_19_generic_edge_include():
    result = jsonable_encoder(obj={'name': 'Firulais', 'owner': {'name': 'Foo'}}, include='')
    assert type(result).__name__ == 'dict'

def test_jsonable_encoder_20_generic_edge_include():
    with pytest.raises(TypeError):
        jsonable_encoder(obj={'name': 'Firulais', 'owner': {'name': 'Foo'}}, include=0)
