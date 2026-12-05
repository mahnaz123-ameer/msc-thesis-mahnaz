from fastapi._compat.shared import is_uploadfile_sequence_annotation
import pytest


def test_is_uploadfile_sequence_annotation_01_baseline_example():
    result = is_uploadfile_sequence_annotation(annotation=None)
    assert type(result).__name__ == 'bool'

def test_is_uploadfile_sequence_annotation_02_any_type_edge_annotation():
    result = is_uploadfile_sequence_annotation(annotation='')
    assert type(result).__name__ == 'bool'

def test_is_uploadfile_sequence_annotation_03_any_type_edge_annotation():
    result = is_uploadfile_sequence_annotation(annotation=0)
    assert type(result).__name__ == 'bool'

def test_is_uploadfile_sequence_annotation_04_any_type_edge_annotation():
    result = is_uploadfile_sequence_annotation(annotation=1)
    assert type(result).__name__ == 'bool'

def test_is_uploadfile_sequence_annotation_05_any_type_edge_annotation():
    result = is_uploadfile_sequence_annotation(annotation=-1)
    assert type(result).__name__ == 'bool'

def test_is_uploadfile_sequence_annotation_06_any_type_edge_annotation():
    result = is_uploadfile_sequence_annotation(annotation=0.5)
    assert type(result).__name__ == 'bool'

def test_is_uploadfile_sequence_annotation_07_any_type_edge_annotation():
    result = is_uploadfile_sequence_annotation(annotation='x')
    assert type(result).__name__ == 'bool'

def test_is_uploadfile_sequence_annotation_08_any_type_edge_annotation():
    result = is_uploadfile_sequence_annotation(annotation='1')
    assert type(result).__name__ == 'bool'

def test_is_uploadfile_sequence_annotation_09_any_type_edge_annotation():
    result = is_uploadfile_sequence_annotation(annotation=[])
    assert type(result).__name__ == 'bool'

def test_is_uploadfile_sequence_annotation_10_any_type_edge_annotation():
    result = is_uploadfile_sequence_annotation(annotation=[1])
    assert type(result).__name__ == 'bool'

def test_is_uploadfile_sequence_annotation_11_any_type_edge_annotation():
    result = is_uploadfile_sequence_annotation(annotation=[1, 2])
    assert type(result).__name__ == 'bool'

def test_is_uploadfile_sequence_annotation_12_any_type_edge_annotation():
    result = is_uploadfile_sequence_annotation(annotation={})
    assert type(result).__name__ == 'bool'

def test_is_uploadfile_sequence_annotation_13_any_type_edge_annotation():
    result = is_uploadfile_sequence_annotation(annotation={'x': 1})
    assert type(result).__name__ == 'bool'

def test_is_uploadfile_sequence_annotation_14_any_type_edge_annotation():
    result = is_uploadfile_sequence_annotation(annotation={'items': []})
    assert type(result).__name__ == 'bool'
