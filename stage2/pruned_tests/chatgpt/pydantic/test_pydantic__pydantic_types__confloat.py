from pydantic.types import confloat
import json
import pytest


def test_confloat_01_normal_example():
    result = confloat()
    assert type(result).__name__ == '_AnnotatedAlias'

def test_confloat_02_default_strict():
    result = confloat(strict=None)
    assert type(result).__name__ == '_AnnotatedAlias'

def test_confloat_03_no_strict():
    result = confloat(strict=False)
    assert type(result).__name__ == '_AnnotatedAlias'

def test_confloat_04_example_gt():
    result = confloat(gt=1.5)
    assert type(result).__name__ == '_AnnotatedAlias'

def test_confloat_05_default_gt():
    result = confloat(gt=None)
    assert type(result).__name__ == '_AnnotatedAlias'

def test_confloat_06_zero_gt():
    result = confloat(gt=0)
    assert type(result).__name__ == '_AnnotatedAlias'

def test_confloat_07_one_gt():
    result = confloat(gt=1)
    assert type(result).__name__ == '_AnnotatedAlias'

def test_confloat_08_gt():
    result = confloat(gt=10)
    assert type(result).__name__ == '_AnnotatedAlias'

def test_confloat_09_gt():
    result = confloat(gt=100)
    assert type(result).__name__ == '_AnnotatedAlias'

def test_confloat_10_negative_gt():
    result = confloat(gt=-1)
    assert type(result).__name__ == '_AnnotatedAlias'
