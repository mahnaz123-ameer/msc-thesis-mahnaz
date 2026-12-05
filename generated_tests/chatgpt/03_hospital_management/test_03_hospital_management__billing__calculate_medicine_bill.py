from billing import calculate_medicine_bill
import json
import pytest


def test_calculate_medicine_bill_01_normal_example():
    result = calculate_medicine_bill(medicines=[])
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_medicine_bill_02_list_of_numbers_medicines():
    with pytest.raises(TypeError):
        calculate_medicine_bill(medicines=[1, 2, 3])

def test_calculate_medicine_bill_03_list_of_texts_medicines():
    with pytest.raises(ValueError):
        calculate_medicine_bill(medicines=['a', 'b'])

def test_calculate_medicine_bill_04_none_input_medicines():
    result = calculate_medicine_bill(medicines=None)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_medicine_bill_05_single_element_medicines():
    with pytest.raises(TypeError):
        calculate_medicine_bill(medicines=[1])

def test_calculate_medicine_bill_06_duplicate_elements_medicines():
    with pytest.raises(TypeError):
        calculate_medicine_bill(medicines=[1, 1])

def test_calculate_medicine_bill_additional_07_edge_collection_medicines():
    with pytest.raises(TypeError):
        calculate_medicine_bill(medicines=[2])

def test_calculate_medicine_bill_additional_08_edge_collection_medicines():
    with pytest.raises(ValueError):
        calculate_medicine_bill(medicines=['x'])

def test_calculate_medicine_bill_additional_09_edge_collection_medicines():
    with pytest.raises(ValueError):
        calculate_medicine_bill(medicines=['x', 'y'])

def test_calculate_medicine_bill_additional_10_edge_collection_medicines():
    with pytest.raises(TypeError):
        calculate_medicine_bill(medicines=[0])
