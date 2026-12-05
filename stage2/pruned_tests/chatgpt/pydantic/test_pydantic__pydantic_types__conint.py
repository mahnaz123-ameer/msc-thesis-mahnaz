from pydantic.types import conint
import json
import pytest


def test_conint_01_normal_example():
    result = conint()
    assert type(result).__name__ == '_AnnotatedAlias'

def test_conint_02_default_strict():
    result = conint(strict=None)
    assert type(result).__name__ == '_AnnotatedAlias'

def test_conint_03_no_strict():
    result = conint(strict=False)
    assert type(result).__name__ == '_AnnotatedAlias'

def test_conint_04_example_gt():
    result = conint(gt=1)
    assert type(result).__name__ == '_AnnotatedAlias'

def test_conint_05_default_gt():
    result = conint(gt=None)
    assert type(result).__name__ == '_AnnotatedAlias'

def test_conint_06_zero_gt():
    result = conint(gt=0)
    assert type(result).__name__ == '_AnnotatedAlias'

def test_conint_07_gt():
    result = conint(gt=10)
    assert type(result).__name__ == '_AnnotatedAlias'

def test_conint_08_gt():
    result = conint(gt=100)
    assert type(result).__name__ == '_AnnotatedAlias'

def test_conint_09_negative_gt():
    result = conint(gt=-1)
    assert type(result).__name__ == '_AnnotatedAlias'

def test_conint_10_lower_boundary_gt():
    result = conint(gt=4)
    assert type(result).__name__ == '_AnnotatedAlias'
