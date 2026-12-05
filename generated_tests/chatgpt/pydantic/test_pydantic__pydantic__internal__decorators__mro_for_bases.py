from pydantic._internal._decorators import mro_for_bases
import pytest


def test_mro_for_bases_01_baseline_example():
    result = mro_for_bases(bases=[])
    assert type(result).__name__ == 'tuple'

def test_mro_for_bases_02_list_of_numbers_bases():
    result = mro_for_bases(bases=[1, 2, 3])
    assert type(result).__name__ == 'tuple'

def test_mro_for_bases_03_list_of_texts_bases():
    result = mro_for_bases(bases=['a', 'b'])
    assert type(result).__name__ == 'tuple'

def test_mro_for_bases_04_collection_edge_bases():
    with pytest.raises(TypeError):
        mro_for_bases(bases=None)

def test_mro_for_bases_05_collection_edge_bases():
    result = mro_for_bases(bases=[1])
    assert type(result).__name__ == 'tuple'

def test_mro_for_bases_06_collection_edge_bases():
    result = mro_for_bases(bases=[2])
    assert type(result).__name__ == 'tuple'

def test_mro_for_bases_07_collection_edge_bases():
    result = mro_for_bases(bases=[1, 2])
    assert type(result).__name__ == 'tuple'

def test_mro_for_bases_08_collection_edge_bases():
    with pytest.raises(TypeError):
        mro_for_bases(bases=[1, 1])

def test_mro_for_bases_09_collection_edge_bases():
    result = mro_for_bases(bases=['x'])
    assert type(result).__name__ == 'tuple'

def test_mro_for_bases_10_collection_edge_bases():
    with pytest.raises(TypeError):
        mro_for_bases(bases=[None])

def test_mro_for_bases_11_collection_edge_bases():
    with pytest.raises(TypeError):
        mro_for_bases(bases=[0, 1, 2])
