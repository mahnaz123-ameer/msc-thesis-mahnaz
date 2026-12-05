from safety import get_unreviewed_flags
import json
import pytest


def test_get_unreviewed_flags_01_normal_example():
    result = get_unreviewed_flags(flagged_rides={'FR001': {'reviewed': True}})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_unreviewed_flags_02_empty_flagged_rides():
    result = get_unreviewed_flags(flagged_rides={})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_unreviewed_flags_03_none_input_flagged_rides():
    with pytest.raises(AttributeError):
        get_unreviewed_flags(flagged_rides=None)

def test_get_unreviewed_flags_04_unmatched_key_flagged_rides():
    with pytest.raises(TypeError):
        get_unreviewed_flags(flagged_rides={'__edge__': 1})

def test_get_unreviewed_flags_additional_05_alternate_mapping_flagged_ri():
    with pytest.raises(TypeError):
        get_unreviewed_flags(flagged_rides={'__case_0__': 0})

def test_get_unreviewed_flags_additional_06_alternate_mapping_flagged_ri():
    with pytest.raises(TypeError):
        get_unreviewed_flags(flagged_rides={'__case_1__': 1})

def test_get_unreviewed_flags_additional_07_alternate_mapping_flagged_ri():
    with pytest.raises(TypeError):
        get_unreviewed_flags(flagged_rides={'__case_2__': 2})

def test_get_unreviewed_flags_additional_08_alternate_mapping_flagged_ri():
    with pytest.raises(TypeError):
        get_unreviewed_flags(flagged_rides={'__case_3__': 3})

def test_get_unreviewed_flags_additional_09_alternate_mapping_flagged_ri():
    with pytest.raises(TypeError):
        get_unreviewed_flags(flagged_rides={'__case_4__': 4})

def test_get_unreviewed_flags_additional_10_alternate_mapping_flagged_ri():
    with pytest.raises(TypeError):
        get_unreviewed_flags(flagged_rides={'__case_5__': 5})
