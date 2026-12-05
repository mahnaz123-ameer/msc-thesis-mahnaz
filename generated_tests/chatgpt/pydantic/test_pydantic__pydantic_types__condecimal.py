from pydantic.types import condecimal
import json
import pytest


def test_condecimal_01_normal_example():
    result = condecimal()
    assert type(result).__name__ == '_AnnotatedAlias'

def test_condecimal_02_default_strict():
    result = condecimal(strict=None)
    assert type(result).__name__ == '_AnnotatedAlias'

def test_condecimal_03_no_strict():
    result = condecimal(strict=False)
    assert type(result).__name__ == '_AnnotatedAlias'

def test_condecimal_04_from_the_library_s_tests_gt():
    result = condecimal(gt=5)
    assert type(result).__name__ == '_AnnotatedAlias'

def test_condecimal_05_example_gt():
    result = condecimal(gt=1)
    assert type(result).__name__ == '_AnnotatedAlias'

def test_condecimal_06_default_gt():
    result = condecimal(gt=None)
    assert type(result).__name__ == '_AnnotatedAlias'

def test_condecimal_07_gt():
    result = condecimal(gt=10)
    assert type(result).__name__ == '_AnnotatedAlias'

def test_condecimal_08_gt():
    result = condecimal(gt=100)
    assert type(result).__name__ == '_AnnotatedAlias'

def test_condecimal_09_negative_gt():
    result = condecimal(gt=-1)
    assert type(result).__name__ == '_AnnotatedAlias'

def test_condecimal_10_from_the_library_s_tests_ge():
    result = condecimal(ge=5)
    assert type(result).__name__ == '_AnnotatedAlias'
