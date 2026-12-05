import pytest
from attr import define, field
from attr.exceptions import NotCallableError
from attr.validators import is_callable


@define
class Dummy:
    attr: object = field(validator=is_callable())


def test_callable_normal():
    """Test that a callable (like a function or lambda) passes validation."""
    def sample_func():
        pass

    # Should not raise any exception
    Dummy(attr=sample_func)
    Dummy(attr=lambda: None)
    Dummy(attr=int)


def test_callable_edge_cases():
    """Test edge cases like callable classes (instances with __call__ method)."""
    class CallableClass:
        def __call__(self):
            pass

    # Should not raise any exception
    Dummy(attr=CallableClass())


def test_not_callable_invalid():
    """Test that non-callable values raise NotCallableError with appropriate message."""
    non_callables = [
        None,
        42,
        "string",
        3.14,
        [1, 2, 3],
        {"a": 1},
        (1, 2),
    ]

    for val in non_callables:
        with pytest.raises(NotCallableError) as exc_info:
            Dummy(attr=val)

        # Verify error message contains helpful details
        err_msg = str(exc_info.value)
        assert "attr" in err_msg
        assert repr(val) in err_msg
