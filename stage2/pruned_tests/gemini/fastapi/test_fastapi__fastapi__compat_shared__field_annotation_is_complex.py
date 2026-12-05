from typing import Annotated, Optional, Union
import pytest
from fastapi._compat.shared import field_annotation_is_complex


def test_field_annotation_is_complex_scalars():
    assert field_annotation_is_complex(int) is False
    assert field_annotation_is_complex(str) is False
    assert field_annotation_is_complex(Optional[int]) is False


def test_field_annotation_is_complex_containers():
    assert field_annotation_is_complex(list[int]) is True
    assert field_annotation_is_complex(dict[str, int]) is True
    assert field_annotation_is_complex(Union[int, list[str]]) is True
    assert field_annotation_is_complex(Annotated[dict[str, int], "meta"]) is True
    assert field_annotation_is_complex(Annotated[int, "meta"]) is False
