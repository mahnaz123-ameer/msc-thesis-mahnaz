import io
from typing import Any
import pytest
from requests._types import has_read


class CustomReaderWithReadAttr:
    """An object that explicitly has a 'read' attribute/method."""
    def read(self, size: int = -1) -> str:
        return ""


class CustomReaderWithGetattr:
    """An object that implements __getattr__ to dynamically handle 'read'."""
    def __getattr__(self, name: str) -> Any:
        if name == "read":
            return lambda size=-1: ""
        raise AttributeError(f"'{self.__class__.__name__}' object has no attribute '{name}'")


class CustomReaderWithoutRead:
    """An object that does not support reading and has no 'read' attribute."""
    def write(self, data: str) -> None:
        pass


@pytest.mark.parametrize(
    "obj, expected",
    [
        # Normal cases: Standard file-like objects (SupportsRead instances)
        (io.StringIO("test data"), True),
        (io.BytesIO(b"test data"), True),
        
        # Normal cases: Objects with an explicit 'read' method/attribute
        (CustomReaderWithReadAttr(), True),
        
        # Edge cases: Objects with dynamic attribute access (__getattr__) providing 'read'
        (CustomReaderWithGetattr(), True),
        
        # Edge / Invalid cases: Objects without read capabilities
        (CustomReaderWithoutRead(), False),
        (None, False),
        (12345, False),
        ("just a string", False),
        (b"just bytes", False),
        ([], False),
        ({}, False),
    ],
)
def test_has_read(obj: Any, expected: bool) -> None:
    assert has_read(obj) == expected
