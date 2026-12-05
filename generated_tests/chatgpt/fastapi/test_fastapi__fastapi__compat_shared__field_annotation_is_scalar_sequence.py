from fastapi._compat.shared import field_annotation_is_scalar_sequence
import pytest


def test_field_annotation_is_scalar_sequence_01_baseline_example():
    result = field_annotation_is_scalar_sequence(annotation=None)
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_scalar_sequence_02_any_type_edge_annotation():
    result = field_annotation_is_scalar_sequence(annotation='')
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_scalar_sequence_03_any_type_edge_annotation():
    result = field_annotation_is_scalar_sequence(annotation=0)
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_scalar_sequence_04_any_type_edge_annotation():
    result = field_annotation_is_scalar_sequence(annotation=1)
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_scalar_sequence_05_any_type_edge_annotation():
    result = field_annotation_is_scalar_sequence(annotation=-1)
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_scalar_sequence_06_any_type_edge_annotation():
    result = field_annotation_is_scalar_sequence(annotation=0.5)
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_scalar_sequence_07_any_type_edge_annotation():
    result = field_annotation_is_scalar_sequence(annotation='x')
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_scalar_sequence_08_any_type_edge_annotation():
    result = field_annotation_is_scalar_sequence(annotation='1')
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_scalar_sequence_09_any_type_edge_annotation():
    result = field_annotation_is_scalar_sequence(annotation=[])
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_scalar_sequence_10_any_type_edge_annotation():
    result = field_annotation_is_scalar_sequence(annotation=[1])
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_scalar_sequence_11_any_type_edge_annotation():
    result = field_annotation_is_scalar_sequence(annotation=[1, 2])
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_scalar_sequence_12_any_type_edge_annotation():
    result = field_annotation_is_scalar_sequence(annotation={})
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_scalar_sequence_13_any_type_edge_annotation():
    result = field_annotation_is_scalar_sequence(annotation={'x': 1})
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_scalar_sequence_14_any_type_edge_annotation():
    result = field_annotation_is_scalar_sequence(annotation={'items': []})
    assert type(result).__name__ == 'bool'
