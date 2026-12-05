from pydantic._internal._known_annotated_metadata import expand_grouped_metadata
import json
import pytest


def test_expand_grouped_metadata_01_normal_example():
    result = expand_grouped_metadata(annotations=[])
    assert type(result).__name__ == 'generator'

def test_expand_grouped_metadata_02_list_of_numbers_annotations():
    result = expand_grouped_metadata(annotations=[1, 2, 3])
    assert type(result).__name__ == 'generator'

def test_expand_grouped_metadata_03_list_of_texts_annotations():
    result = expand_grouped_metadata(annotations=['a', 'b'])
    assert type(result).__name__ == 'generator'

def test_expand_grouped_metadata_04_none_input_annotations():
    result = expand_grouped_metadata(annotations=None)
    assert type(result).__name__ == 'generator'

def test_expand_grouped_metadata_05_single_element_annotations():
    result = expand_grouped_metadata(annotations=[1])
    assert type(result).__name__ == 'generator'

def test_expand_grouped_metadata_06_duplicate_elements_annotations():
    result = expand_grouped_metadata(annotations=[1, 1])
    assert type(result).__name__ == 'generator'
