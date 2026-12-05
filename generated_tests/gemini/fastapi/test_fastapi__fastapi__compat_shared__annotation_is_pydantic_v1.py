from typing import Optional, Union
import pytest
from fastapi._compat.shared import annotation_is_pydantic_v1


def test_annotation_is_pydantic_v1_standard_types():
    assert annotation_is_pydantic_v1(int) is False
    assert annotation_is_pydantic_v1(str) is False
    assert annotation_is_pydantic_v1(list[int]) is False
    assert annotation_is_pydantic_v1(Optional[str]) is False


def test_annotation_is_pydantic_v1_mocked_v1_model(monkeypatch):
    class FakeV1Model:
        pass

    monkeypatch.setattr(
        "fastapi._compat.shared.is_pydantic_v1_model_class",
        lambda ann: ann is FakeV1Model,
    )
    assert annotation_is_pydantic_v1(FakeV1Model) is True
    assert annotation_is_pydantic_v1(Optional[FakeV1Model]) is True
    assert annotation_is_pydantic_v1(Union[int, FakeV1Model]) is True
    assert annotation_is_pydantic_v1(list[FakeV1Model]) is True
    assert annotation_is_pydantic_v1(list[int]) is False
