import pytest
from pydantic._internal._known_annotated_metadata import check_metadata


def test_check_metadata_valid():
    check_metadata({"gt": 0, "lt": 10}, ["gt", "lt", "le"], int)
    check_metadata({}, ["gt"], int)


def test_check_metadata_unknown_raises():
    with pytest.raises(TypeError, match="cannot be applied to"):
        check_metadata({"gt": 0, "pattern": ".*"}, ["gt", "lt"], int)
