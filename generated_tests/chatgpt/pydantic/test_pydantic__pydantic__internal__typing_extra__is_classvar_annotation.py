from pydantic._internal._typing_extra import is_classvar_annotation
import pytest


def test_is_classvar_annotation_01_baseline_example():
    result = is_classvar_annotation(None)
    assert type(result).__name__ == 'bool'

def test_is_classvar_annotation_02_any_type_edge_tp():
    result = is_classvar_annotation('')
    assert type(result).__name__ == 'bool'

def test_is_classvar_annotation_03_any_type_edge_tp():
    result = is_classvar_annotation(0)
    assert type(result).__name__ == 'bool'

def test_is_classvar_annotation_04_any_type_edge_tp():
    result = is_classvar_annotation(1)
    assert type(result).__name__ == 'bool'

def test_is_classvar_annotation_05_any_type_edge_tp():
    result = is_classvar_annotation(-1)
    assert type(result).__name__ == 'bool'

def test_is_classvar_annotation_06_any_type_edge_tp():
    result = is_classvar_annotation(0.5)
    assert type(result).__name__ == 'bool'

def test_is_classvar_annotation_07_any_type_edge_tp():
    result = is_classvar_annotation('x')
    assert type(result).__name__ == 'bool'

def test_is_classvar_annotation_08_any_type_edge_tp():
    result = is_classvar_annotation('1')
    assert type(result).__name__ == 'bool'

def test_is_classvar_annotation_09_any_type_edge_tp():
    result = is_classvar_annotation([])
    assert type(result).__name__ == 'bool'

def test_is_classvar_annotation_10_any_type_edge_tp():
    result = is_classvar_annotation([1])
    assert type(result).__name__ == 'bool'

def test_is_classvar_annotation_11_any_type_edge_tp():
    result = is_classvar_annotation([1, 2])
    assert type(result).__name__ == 'bool'

def test_is_classvar_annotation_12_any_type_edge_tp():
    result = is_classvar_annotation({})
    assert type(result).__name__ == 'bool'

def test_is_classvar_annotation_13_any_type_edge_tp():
    result = is_classvar_annotation({'x': 1})
    assert type(result).__name__ == 'bool'

def test_is_classvar_annotation_14_any_type_edge_tp():
    result = is_classvar_annotation({'items': []})
    assert type(result).__name__ == 'bool'
