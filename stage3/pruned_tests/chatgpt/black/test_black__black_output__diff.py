from black.output import diff
import json
import pytest



def test_diff_02_empty_string_a():
    result = diff(a='', b='hello', a_name='hello', b_name='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"--- hello\\n+++ hello\\n@@ -0,0 +1 @@\\n+hello\\n\\\\ No newline at end of file\\n"'


def test_diff_04_none_input_a():
    with pytest.raises(TypeError):
        diff(a=None, b='hello', a_name='hello', b_name='hello')




def test_diff_08_none_input_b():
    with pytest.raises(TypeError):
        diff(a='hello', b=None, a_name='hello', b_name='hello')


