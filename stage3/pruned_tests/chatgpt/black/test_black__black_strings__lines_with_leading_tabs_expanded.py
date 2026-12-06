from black.strings import lines_with_leading_tabs_expanded
import json
import pytest


def test_lines_with_leading_tabs_expanded_01_normal_example():
    result = lines_with_leading_tabs_expanded(s='\tx')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '["    x"]'






def test_lines_with_leading_tabs_expanded_07_none_input_s():
    with pytest.raises(TypeError):
        lines_with_leading_tabs_expanded(s=None)


def test_lines_with_leading_tabs_expanded_additional_09_edge_string_s():
    result = lines_with_leading_tabs_expanded(s='edge')
    assert type(result).__name__ == 'list'

