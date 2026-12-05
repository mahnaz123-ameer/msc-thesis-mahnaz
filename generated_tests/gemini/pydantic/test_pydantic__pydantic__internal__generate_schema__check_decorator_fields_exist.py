from types import SimpleNamespace
import pytest
from pydantic._internal._generate_schema import check_decorator_fields_exist
from pydantic import PydanticUserError


def _make_dec(fields, check_fields=True, cls_ref="MyModel", cls_var_name="validate_x"):
    return SimpleNamespace(
        cls_ref=cls_ref,
        cls_var_name=cls_var_name,
        info=SimpleNamespace(fields=fields, check_fields=check_fields),
    )


def test_check_decorator_fields_exist_valid():
    decs = [_make_dec(("a", "b")), _make_dec(("*",)), _make_dec(("missing",), check_fields=False)]
    check_decorator_fields_exist(decs, ["a", "b", "c"])


def test_check_decorator_fields_exist_empty():
    check_decorator_fields_exist([], ["a"])
    check_decorator_fields_exist([], [])


def test_check_decorator_fields_exist_missing_raises():
    decs = [_make_dec(("a", "nonexistent"))]
    with pytest.raises(PydanticUserError) as exc_info:
        check_decorator_fields_exist(decs, ["a", "b"])
    assert exc_info.value.code == "decorator-missing-field"
