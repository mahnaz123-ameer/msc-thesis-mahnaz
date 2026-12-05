from black.comments import contains_pragma_comment
import json
import pytest


def test_contains_pragma_comment_01_normal_example():
    result = contains_pragma_comment(comment_list=[])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_contains_pragma_comment_02_list_of_numbers_comment_list():
    with pytest.raises(AttributeError):
        contains_pragma_comment(comment_list=[1, 2, 3])

def test_contains_pragma_comment_03_list_of_texts_comment_list():
    with pytest.raises(AttributeError):
        contains_pragma_comment(comment_list=['a', 'b'])

def test_contains_pragma_comment_04_none_input_comment_list():
    with pytest.raises(TypeError):
        contains_pragma_comment(comment_list=None)

def test_contains_pragma_comment_05_single_element_comment_list():
    with pytest.raises(AttributeError):
        contains_pragma_comment(comment_list=[1])

def test_contains_pragma_comment_06_duplicate_elements_comment_list():
    with pytest.raises(AttributeError):
        contains_pragma_comment(comment_list=[1, 1])

def test_contains_pragma_comment_additional_07_edge_collection_comment_list():
    with pytest.raises(AttributeError):
        contains_pragma_comment(comment_list=[2])

def test_contains_pragma_comment_additional_08_edge_collection_comment_list():
    with pytest.raises(AttributeError):
        contains_pragma_comment(comment_list=['x'])

def test_contains_pragma_comment_additional_09_edge_collection_comment_list():
    with pytest.raises(AttributeError):
        contains_pragma_comment(comment_list=['x', 'y'])

def test_contains_pragma_comment_additional_10_edge_collection_comment_list():
    with pytest.raises(AttributeError):
        contains_pragma_comment(comment_list=[0])
