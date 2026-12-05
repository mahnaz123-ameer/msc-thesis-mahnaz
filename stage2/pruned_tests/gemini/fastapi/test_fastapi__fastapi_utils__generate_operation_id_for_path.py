import warnings
import pytest
from fastapi.utils import generate_operation_id_for_path
from fastapi.exceptions import FastAPIDeprecationWarning


def test_generate_operation_id_normal():
    with warnings.catch_warnings(record=True) as record:
        warnings.simplefilter("always")
        result = generate_operation_id_for_path(
            name="get_user", path="/users/{user_id}", method="GET"
        )
        
        assert result == "get_user__users__user_id__get"
        assert len(record) == 1
        assert issubclass(record[0].category, FastAPIDeprecationWarning)
        assert "deprecated" in str(record[0].message)


def test_generate_operation_id_special_characters():
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", FastAPIDeprecationWarning)
        result = generate_operation_id_for_path(
            name="item-detail", path="/items/{item_id}:action", method="POST"
        )
        # \W replaces non-alphanumeric characters (excluding underscores) with '_'
        assert result == "item_detail__items__item_id__action_post"


def test_generate_operation_id_uppercase_method():
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", FastAPIDeprecationWarning)
        result = generate_operation_id_for_path(
            name="createItem", path="/items", method="PUT"
        )
        assert result == "createItem_items_put"


def test_generate_operation_id_edge_case_empty_strings():
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", FastAPIDeprecationWarning)
        result = generate_operation_id_for_path(
            name="", path="", method="DELETE"
        )
        assert result == "__delete"


def test_generate_operation_id_invalid_types():
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", FastAPIDeprecationWarning)
        with pytest.raises(TypeError):
            # Passing non-string arguments should raise a TypeError in string formatting or re.sub
            generate_operation_id_for_path(name=None, path=123, method=["GET"])  # type: ignore
