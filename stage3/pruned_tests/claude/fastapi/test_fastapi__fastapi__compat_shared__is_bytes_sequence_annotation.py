from typing import Annotated, List, Optional, Set, Tuple, Union

import pytest

from fastapi._compat.shared import is_bytes_sequence_annotation


@pytest.mark.parametrize("ann", [List[bytes], list[bytes], Set[bytes], Tuple[bytes, ...]])
def test_bytes_sequences_true(ann):
    assert is_bytes_sequence_annotation(ann) is True


def test_list_of_optional_bytes_true():
    assert is_bytes_sequence_annotation(List[Optional[bytes]]) is True


def test_bare_list_true():
    # no args -> all() over empty is True
    assert is_bytes_sequence_annotation(list) is True


def test_list_of_str_false():
    assert is_bytes_sequence_annotation(List[str]) is False


def test_list_of_int_false():
    assert is_bytes_sequence_annotation(List[int]) is False


def test_bytes_scalar_false():
    assert is_bytes_sequence_annotation(bytes) is False


def test_optional_list_bytes_true():
    assert is_bytes_sequence_annotation(Optional[List[bytes]]) is True


def test_pep604_union_true():
    assert is_bytes_sequence_annotation(list[bytes] | None) is True


def test_union_without_bytes_sequence_false():
    assert is_bytes_sequence_annotation(Union[int, str]) is False
    assert is_bytes_sequence_annotation(Union[List[int], bytes]) is False


def test_union_mixed_true():
    assert is_bytes_sequence_annotation(Union[List[bytes], int]) is True


def test_mixed_tuple_false():
    assert is_bytes_sequence_annotation(Tuple[bytes, int]) is False


def test_nested_list_false():
    assert is_bytes_sequence_annotation(List[List[bytes]]) is False


def test_annotated_bytes_list():
    assert is_bytes_sequence_annotation(Annotated[List[bytes], "m"]) is True


def test_dict_false():
    assert is_bytes_sequence_annotation(dict) is False


def test_non_type_false():
    assert is_bytes_sequence_annotation(None) is False
    assert is_bytes_sequence_annotation(123) is False
