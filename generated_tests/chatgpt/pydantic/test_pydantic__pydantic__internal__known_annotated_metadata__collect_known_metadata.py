from pydantic._internal._known_annotated_metadata import collect_known_metadata
import pytest


def test_collect_known_metadata_01_baseline_example():
    result = collect_known_metadata(annotations=[])
    assert type(result).__name__ == 'tuple'

def test_collect_known_metadata_02_list_of_numbers_annotations():
    result = collect_known_metadata(annotations=[1, 2, 3])
    assert type(result).__name__ == 'tuple'

def test_collect_known_metadata_03_list_of_texts_annotations():
    result = collect_known_metadata(annotations=['a', 'b'])
    assert type(result).__name__ == 'tuple'

def test_collect_known_metadata_04_collection_edge_annotations():
    with pytest.raises(TypeError):
        collect_known_metadata(annotations=None)

def test_collect_known_metadata_05_collection_edge_annotations():
    result = collect_known_metadata(annotations=[1])
    assert type(result).__name__ == 'tuple'

def test_collect_known_metadata_06_collection_edge_annotations():
    result = collect_known_metadata(annotations=[2])
    assert type(result).__name__ == 'tuple'

def test_collect_known_metadata_07_collection_edge_annotations():
    result = collect_known_metadata(annotations=[1, 2])
    assert type(result).__name__ == 'tuple'

def test_collect_known_metadata_08_collection_edge_annotations():
    result = collect_known_metadata(annotations=[1, 1])
    assert type(result).__name__ == 'tuple'

def test_collect_known_metadata_09_collection_edge_annotations():
    result = collect_known_metadata(annotations=['x'])
    assert type(result).__name__ == 'tuple'

def test_collect_known_metadata_10_collection_edge_annotations():
    result = collect_known_metadata(annotations=[None])
    assert type(result).__name__ == 'tuple'

def test_collect_known_metadata_11_collection_edge_annotations():
    result = collect_known_metadata(annotations=[0, 1, 2])
    assert type(result).__name__ == 'tuple'
