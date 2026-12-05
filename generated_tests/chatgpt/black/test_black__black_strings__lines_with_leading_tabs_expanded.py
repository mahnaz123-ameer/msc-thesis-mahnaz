from black.strings import lines_with_leading_tabs_expanded
import json
import pytest


def test_lines_with_leading_tabs_expanded_01_normal_example():
    result = lines_with_leading_tabs_expanded(s='\tx')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '["    x"]'

def test_lines_with_leading_tabs_expanded_02_from_the_library_s_tests_s():
    result = lines_with_leading_tabs_expanded(s='\t\tx')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '["        x"]'

def test_lines_with_leading_tabs_expanded_03_from_the_library_s_tests_s():
    result = lines_with_leading_tabs_expanded(s='\tx\n  y')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '["    x", "  y"]'

def test_lines_with_leading_tabs_expanded_04_example_s():
    result = lines_with_leading_tabs_expanded(s='hello world')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '["hello world"]'

def test_lines_with_leading_tabs_expanded_05_empty_string_s():
    result = lines_with_leading_tabs_expanded(s='')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[""]'

def test_lines_with_leading_tabs_expanded_06_missing_value_s():
    result = lines_with_leading_tabs_expanded(s='__missing__')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '["__missing__"]'

def test_lines_with_leading_tabs_expanded_07_none_input_s():
    with pytest.raises(TypeError):
        lines_with_leading_tabs_expanded(s=None)

def test_lines_with_leading_tabs_expanded_08_alternate_value_s():
    result = lines_with_leading_tabs_expanded(s='\tx_edge')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '["    x_edge"]'

def test_lines_with_leading_tabs_expanded_additional_09_edge_string_s():
    result = lines_with_leading_tabs_expanded(s='edge')
    assert type(result).__name__ == 'list'

def test_lines_with_leading_tabs_expanded_additional_10_edge_string_s():
    result = lines_with_leading_tabs_expanded(s='test')
    assert type(result).__name__ == 'list'
