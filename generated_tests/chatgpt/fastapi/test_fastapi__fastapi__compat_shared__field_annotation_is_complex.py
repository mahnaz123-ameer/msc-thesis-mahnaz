from fastapi._compat.shared import field_annotation_is_complex
import pytest


def test_field_annotation_is_complex_01_baseline_example():
    result = field_annotation_is_complex(annotation=None)
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_complex_02_any_type_edge_annotation():
    result = field_annotation_is_complex(annotation='')
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_complex_03_any_type_edge_annotation():
    result = field_annotation_is_complex(annotation=0)
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_complex_04_any_type_edge_annotation():
    result = field_annotation_is_complex(annotation=1)
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_complex_05_any_type_edge_annotation():
    result = field_annotation_is_complex(annotation=-1)
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_complex_06_any_type_edge_annotation():
    result = field_annotation_is_complex(annotation=0.5)
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_complex_07_any_type_edge_annotation():
    result = field_annotation_is_complex(annotation='x')
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_complex_08_any_type_edge_annotation():
    result = field_annotation_is_complex(annotation='1')
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_complex_09_any_type_edge_annotation():
    result = field_annotation_is_complex(annotation=[])
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_complex_10_any_type_edge_annotation():
    result = field_annotation_is_complex(annotation=[1])
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_complex_11_any_type_edge_annotation():
    result = field_annotation_is_complex(annotation=[1, 2])
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_complex_12_any_type_edge_annotation():
    result = field_annotation_is_complex(annotation={})
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_complex_13_any_type_edge_annotation():
    result = field_annotation_is_complex(annotation={'x': 1})
    assert type(result).__name__ == 'bool'

def test_field_annotation_is_complex_14_any_type_edge_annotation():
    result = field_annotation_is_complex(annotation={'items': []})
    assert type(result).__name__ == 'bool'
