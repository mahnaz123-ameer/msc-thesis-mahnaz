from fastapi._compat.shared import is_uploadfile_or_nonable_uploadfile_annotation
import json
import pytest


def test_is_uploadfile_or_nonable_uploadfile_annotation_01_normal_example():
    result = is_uploadfile_or_nonable_uploadfile_annotation(annotation=None)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_uploadfile_or_nonable_uploadfile_annotation_02_empty_value_annotation():
    result = is_uploadfile_or_nonable_uploadfile_annotation(annotation='')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_uploadfile_or_nonable_uploadfile_annotation_03_zero_value_annotation():
    result = is_uploadfile_or_nonable_uploadfile_annotation(annotation=0)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_uploadfile_or_nonable_uploadfile_annotation_additional_04_edge_value_annotation():
    result = is_uploadfile_or_nonable_uploadfile_annotation(annotation=1)
    assert type(result).__name__ == 'bool'

def test_is_uploadfile_or_nonable_uploadfile_annotation_additional_05_edge_value_annotation():
    result = is_uploadfile_or_nonable_uploadfile_annotation(annotation=[])
    assert type(result).__name__ == 'bool'

def test_is_uploadfile_or_nonable_uploadfile_annotation_additional_06_edge_value_annotation():
    result = is_uploadfile_or_nonable_uploadfile_annotation(annotation={})
    assert type(result).__name__ == 'bool'

def test_is_uploadfile_or_nonable_uploadfile_annotation_edge_07():
    result = is_uploadfile_or_nonable_uploadfile_annotation(annotation=-1)
    assert type(result).__name__ == 'bool'


def test_is_uploadfile_or_nonable_uploadfile_annotation_edge_08():
    result = is_uploadfile_or_nonable_uploadfile_annotation(annotation=1.5)
    assert type(result).__name__ == 'bool'


def test_is_uploadfile_or_nonable_uploadfile_annotation_edge_09():
    result = is_uploadfile_or_nonable_uploadfile_annotation(annotation=True)
    assert type(result).__name__ == 'bool'


def test_is_uploadfile_or_nonable_uploadfile_annotation_edge_10():
    result = is_uploadfile_or_nonable_uploadfile_annotation(annotation=False)
    assert type(result).__name__ == 'bool'
