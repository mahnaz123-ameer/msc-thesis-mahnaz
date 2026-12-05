import pytest
from attr.validators import optional


class DummyValidator:
    def __init__(self, fail=False):
        self.fail = fail
        self.called_with = []

    def __call__(self, inst, attr, value):
        self.called_with.append((inst, attr, value))
        if self.fail:
            raise ValueError("Validation failed")


class DummyInst:
    pass


class DummyAttr:
    name = "test_attr"


def test_optional_none_value():
    """Test that None values bypass the sub-validator successfully."""
    sub = DummyValidator()
    val = optional(sub)
    inst = DummyInst()
    attr = DummyAttr()

    # Should not raise any exception when value is None
    val(inst, attr, None)
    assert sub.called_with == []


def test_optional_valid_non_none_value():
    """Test that non-None values are passed to the sub-validator."""
    sub = DummyValidator(fail=False)
    val = optional(sub)
    inst = DummyInst()
    attr = DummyAttr()

    val(inst, attr, "hello")
    assert sub.called_with == [(inst, attr, "hello")]


def test_optional_invalid_non_none_value():
    """Test that exceptions from the sub-validator are propagated for non-None values."""
    sub = DummyValidator(fail=True)
    val = optional(sub)
    inst = DummyInst()
    attr = DummyAttr()

    with pytest.raises(ValueError, match="Validation failed"):
        val(inst, attr, "hello")
    assert sub.called_with == [(inst, attr, "hello")]


def test_optional_with_list_of_validators():
    """Test that a list of validators can be passed and all are executed for non-None values."""
    sub1 = DummyValidator(fail=False)
    sub2 = DummyValidator(fail=False)
    val = optional([sub1, sub2])
    inst = DummyInst()
    attr = DummyAttr()

    # None should bypass all validators in the list
    val(inst, attr, None)
    assert sub1.called_with == []
    assert sub2.called_with == []

    # Non-None should invoke both validators via _AndValidator
    val(inst, attr, 42)
    assert sub1.called_with == [(inst, attr, 42)]
    assert sub2.called_with == [(inst, attr, 42)]


def test_optional_with_tuple_of_validators():
    """Test that a tuple of validators can be passed and all are executed for non-None values."""
    sub1 = DummyValidator(fail=False)
    sub2 = DummyValidator(fail=False)
    val = optional((sub1, sub2))
    inst = DummyInst()
    attr = DummyAttr()

    # None should bypass all validators in the tuple
    val(inst, attr, None)
    assert sub1.called_with == []
    assert sub2.called_with == []

    # Non-None should invoke both validators
    val(inst, attr, 100)
    assert sub1.called_with == [(inst, attr, 100)]
    assert sub2.called_with == [(inst, attr, 100)]


def test_optional_list_validator_failure():
    """Test that if one validator in a list fails, the exception is raised."""
    sub1 = DummyValidator(fail=False)
    sub2 = DummyValidator(fail=True)
    val = optional([sub1, sub2])
    inst = DummyInst()
    attr = DummyAttr()

    with pytest.raises(ValueError, match="Validation failed"):
        val(inst, attr, 42)
    
    assert sub1.called_with == [(inst, attr, 42)]
    assert sub2.called_with == [(inst, attr, 42)]
