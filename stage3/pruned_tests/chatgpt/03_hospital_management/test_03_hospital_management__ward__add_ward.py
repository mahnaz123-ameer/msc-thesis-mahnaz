from ward import add_ward
import json
import pytest


def test_add_ward_01_normal_example():
    result = add_ward(wards={}, ward_id='WAR001', name='Alice', ward_type='standard', total_beds=10)
    assert type(result).__name__ == 'tuple'

def test_add_ward_02_none_input_wards():
    with pytest.raises(TypeError):
        add_ward(wards=None, ward_id='WAR001', name='Alice', ward_type='standard', total_beds=10)

def test_add_ward_03_unmatched_key_wards():
    result = add_ward(wards={'__edge__': 1}, ward_id='WAR001', name='Alice', ward_type='standard', total_beds=10)
    assert type(result).__name__ == 'tuple'



def test_add_ward_06_none_input_ward_id():
    result = add_ward(wards={}, ward_id=None, name='Alice', ward_type='standard', total_beds=10)
    assert type(result).__name__ == 'tuple'




def test_add_ward_10_none_input_name():
    result = add_ward(wards={}, ward_id='WAR001', name=None, ward_type='standard', total_beds=10)
    assert type(result).__name__ == 'tuple'
