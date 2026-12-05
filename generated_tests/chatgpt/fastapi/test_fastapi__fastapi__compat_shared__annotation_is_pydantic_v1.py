from fastapi._compat.shared import annotation_is_pydantic_v1
import pytest


def test_annotation_is_pydantic_v1_01_baseline_example():
    result = annotation_is_pydantic_v1(annotation=None)
    assert type(result).__name__ == 'bool'

def test_annotation_is_pydantic_v1_02_any_type_edge_annotation():
    result = annotation_is_pydantic_v1(annotation='')
    assert type(result).__name__ == 'bool'

def test_annotation_is_pydantic_v1_03_any_type_edge_annotation():
    result = annotation_is_pydantic_v1(annotation=0)
    assert type(result).__name__ == 'bool'

def test_annotation_is_pydantic_v1_04_any_type_edge_annotation():
    result = annotation_is_pydantic_v1(annotation=1)
    assert type(result).__name__ == 'bool'

def test_annotation_is_pydantic_v1_05_any_type_edge_annotation():
    result = annotation_is_pydantic_v1(annotation=-1)
    assert type(result).__name__ == 'bool'

def test_annotation_is_pydantic_v1_06_any_type_edge_annotation():
    result = annotation_is_pydantic_v1(annotation=0.5)
    assert type(result).__name__ == 'bool'

def test_annotation_is_pydantic_v1_07_any_type_edge_annotation():
    result = annotation_is_pydantic_v1(annotation='x')
    assert type(result).__name__ == 'bool'

def test_annotation_is_pydantic_v1_08_any_type_edge_annotation():
    result = annotation_is_pydantic_v1(annotation='1')
    assert type(result).__name__ == 'bool'

def test_annotation_is_pydantic_v1_09_any_type_edge_annotation():
    result = annotation_is_pydantic_v1(annotation=[])
    assert type(result).__name__ == 'bool'

def test_annotation_is_pydantic_v1_10_any_type_edge_annotation():
    result = annotation_is_pydantic_v1(annotation=[1])
    assert type(result).__name__ == 'bool'

def test_annotation_is_pydantic_v1_11_any_type_edge_annotation():
    result = annotation_is_pydantic_v1(annotation=[1, 2])
    assert type(result).__name__ == 'bool'

def test_annotation_is_pydantic_v1_12_any_type_edge_annotation():
    result = annotation_is_pydantic_v1(annotation={})
    assert type(result).__name__ == 'bool'

def test_annotation_is_pydantic_v1_13_any_type_edge_annotation():
    result = annotation_is_pydantic_v1(annotation={'x': 1})
    assert type(result).__name__ == 'bool'

def test_annotation_is_pydantic_v1_14_any_type_edge_annotation():
    result = annotation_is_pydantic_v1(annotation={'items': []})
    assert type(result).__name__ == 'bool'
