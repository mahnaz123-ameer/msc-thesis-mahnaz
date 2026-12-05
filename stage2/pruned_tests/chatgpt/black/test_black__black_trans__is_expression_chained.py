from black.trans import is_expression_chained
import json
import pytest


def test_is_expression_chained_01_normal_example():
    result = is_expression_chained(chained_leaves=[])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_is_expression_chained_02_list_of_numbers_chained_leaves():
    with pytest.raises(AttributeError):
        is_expression_chained(chained_leaves=[1, 2, 3])

def test_is_expression_chained_03_list_of_texts_chained_leaves():
    with pytest.raises(AttributeError):
        is_expression_chained(chained_leaves=['a', 'b'])

def test_is_expression_chained_04_none_input_chained_leaves():
    with pytest.raises(TypeError):
        is_expression_chained(chained_leaves=None)

def test_is_expression_chained_05_single_element_chained_leaves():
    result = is_expression_chained(chained_leaves=[1])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_is_expression_chained_06_duplicate_elements_chained_leaves():
    with pytest.raises(AttributeError):
        is_expression_chained(chained_leaves=[1, 1])

def test_is_expression_chained_additional_07_edge_collection_chained_leav():
    result = is_expression_chained(chained_leaves=[2])
    assert type(result).__name__ == 'bool'

def test_is_expression_chained_additional_08_edge_collection_chained_leav():
    result = is_expression_chained(chained_leaves=['x'])
    assert type(result).__name__ == 'bool'

def test_is_expression_chained_additional_09_edge_collection_chained_leav():
    with pytest.raises(AttributeError):
        is_expression_chained(chained_leaves=['x', 'y'])

def test_is_expression_chained_additional_10_edge_collection_chained_leav():
    result = is_expression_chained(chained_leaves=[0])
    assert type(result).__name__ == 'bool'
