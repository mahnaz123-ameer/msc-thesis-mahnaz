from pydantic.types import conbytes
import json
import pytest


def test_conbytes_01_normal_example():
    result = conbytes()
    assert type(result).__name__ == '_AnnotatedAlias'

def test_conbytes_02_example_min_length():
    result = conbytes(min_length=10)
    assert type(result).__name__ == '_AnnotatedAlias'

def test_conbytes_03_default_min_length():
    result = conbytes(min_length=None)
    assert type(result).__name__ == '_AnnotatedAlias'




def test_conbytes_07_negative_min_length():
    result = conbytes(min_length=-1)
    assert type(result).__name__ == '_AnnotatedAlias'



def test_conbytes_10_example_max_length():
    result = conbytes(max_length=10)
    assert type(result).__name__ == '_AnnotatedAlias'
