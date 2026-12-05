import pytest
from requests.hooks import default_hooks


def test_returns_dict():
    assert isinstance(default_hooks(), dict)


def test_contains_response_event():
    assert "response" in default_hooks()


def test_expected_structure():
    assert default_hooks() == {"response": []}


def test_all_values_are_empty_lists():
    for value in default_hooks().values():
        assert isinstance(value, list)
        assert value == []


def test_each_call_returns_new_dict():
    a = default_hooks()
    b = default_hooks()
    assert a == b
    assert a is not b


def test_lists_are_not_shared_between_calls():
    a = default_hooks()
    a["response"].append(lambda r, **kw: r)
    b = default_hooks()
    assert b["response"] == []


def test_mutating_result_does_not_affect_future_calls():
    a = default_hooks()
    a["custom"] = [print]
    assert "custom" not in default_hooks()


def test_takes_no_arguments():
    with pytest.raises(TypeError):
        default_hooks("response")
