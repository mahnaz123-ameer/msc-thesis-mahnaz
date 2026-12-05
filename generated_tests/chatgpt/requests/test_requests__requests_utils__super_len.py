import io
import warnings
from unittest.mock import Mock, patch

import pytest

from requests.utils import super_len


def test_returns_length_of_string():
    assert super_len("hello") == 5


def test_returns_length_of_empty_string():
    assert super_len("") == 0


def test_returns_length_of_ascii_string():
    assert super_len("Requests") == 8


def test_returns_length_of_unicode_string():
    assert super_len("こんにちは") == len("こんにちは".encode("utf-8"))


def test_returns_length_of_bytes():
    assert super_len(b"hello") == 5


def test_returns_length_of_empty_bytes():
    assert super_len(b"") == 0


def test_returns_length_of_bytearray():
    assert super_len(bytearray(b"hello")) == 5


def test_returns_length_of_list():
    assert super_len([1, 2, 3]) == 3


def test_returns_length_of_empty_list():
    assert super_len([]) == 0


def test_returns_length_of_tuple():
    assert super_len((1, 2, 3)) == 3


def test_returns_length_of_dictionary():
    assert super_len({"a": 1, "b": 2}) == 2


def test_returns_length_of_set():
    assert super_len({1, 2, 3}) == 3


def test_prefers_len_over_len_attribute():
    class CustomObject:
        len = 100

        def __len__(self):
            return 10

    assert super_len(CustomObject()) == 10


def test_uses_len_attribute_when_len_method_is_missing():
    class CustomObject:
        len = 42

    assert super_len(CustomObject()) == 42


def test_uses_zero_when_len_attribute_is_zero():
    class CustomObject:
        len = 0

    assert super_len(CustomObject()) == 0


def test_uses_len_attribute_when_it_is_negative():
    class CustomObject:
        len = -5

    assert super_len(CustomObject()) == 0


def test_returns_zero_for_object_without_length_attributes():
    class CustomObject:
        pass

    assert super_len(CustomObject()) == 0


def test_returns_zero_for_none():
    assert super_len(None) == 0


def test_returns_zero_for_integer():
    assert super_len(123) == 0


def test_returns_zero_for_float():
    assert super_len(12.5) == 0


def test_returns_zero_for_boolean():
    assert super_len(True) == 0


def test_returns_remaining_length_of_bytes_io():
    obj = io.BytesIO(b"hello world")

    assert super_len(obj) == 11


def test_returns_remaining_length_of_string_io():
    obj = io.StringIO("hello world")

    assert super_len(obj) == 11


def test_returns_remaining_length_after_partial_read_bytes_io():
    obj = io.BytesIO(b"hello world")
    obj.read(5)

    assert super_len(obj) == 6


def test_returns_remaining_length_after_partial_read_string_io():
    obj = io.StringIO("hello world")
    obj.read(5)

    assert super_len(obj) == 6


def test_returns_zero_for_bytes_io_at_end():
    obj = io.BytesIO(b"hello")
    obj.seek(0, 2)

    assert super_len(obj) == 0


def test_returns_zero_for_string_io_at_end():
    obj = io.StringIO("hello")
    obj.seek(0, 2)

    assert super_len(obj) == 0


def test_restores_original_position_of_bytes_io():
    obj = io.BytesIO(b"hello world")
    obj.seek(4)

    super_len(obj)

    assert obj.tell() == 4


def test_restores_original_position_of_string_io():
    obj = io.StringIO("hello world")
    obj.seek(4)

    super_len(obj)

    assert obj.tell() == 4


def test_handles_empty_bytes_io():
    assert super_len(io.BytesIO()) == 0


def test_handles_empty_string_io():
    assert super_len(io.StringIO()) == 0


def test_returns_remaining_length_for_custom_seekable_object():
    class CustomFile:
        def __init__(self):
            self.position = 3
            self.content = "abcdefgh"

        def tell(self):
            return self.position

        def seek(self, position, whence=0):
            if whence == 2:
                self.position = len(self.content)
            else:
                self.position = position

        def read(self, size=-1):
            result = self.content[self.position:]
            self.position = len(self.content)
            return result

    obj = CustomFile()

    assert super_len(obj) == 5
    assert obj.position == 3


def test_returns_zero_when_seek_raises_oserror():
    class CustomFile:
        def tell(self):
            return 0

        def seek(self, position, whence=0):
            raise OSError("seek failed")

    assert super_len(CustomFile()) == 0


def test_returns_zero_when_tell_raises_oserror_without_known_length():
    class CustomFile:
        def tell(self):
            raise OSError("tell failed")

    assert super_len(CustomFile()) == 0


def test_returns_zero_when_tell_raises_oserror_with_known_length():
    class CustomFile:
        def __len__(self):
            return 10

        def tell(self):
            raise OSError("tell failed")

    assert super_len(CustomFile()) == 0


def test_returns_remaining_length_when_tell_position_is_nonzero():
    class CustomFile:
        def __len__(self):
            return 20

        def tell(self):
            return 7

    assert super_len(CustomFile()) == 13


def test_returns_zero_when_current_position_exceeds_length():
    class CustomFile:
        def __len__(self):
            return 5

        def tell(self):
            return 10

    assert super_len(CustomFile()) == 0


def test_returns_zero_when_current_position_is_negative_and_length_is_zero():
    class CustomFile:
        def __len__(self):
            return 0

        def tell(self):
            return -5

    assert super_len(CustomFile()) == 5


def test_uses_fileno_when_len_and_len_attribute_are_missing():
    class CustomFile:
        mode = "rb"

        def fileno(self):
            return 123

    with patch("requests.utils.os.fstat") as mock_fstat:
        mock_fstat.return_value.st_size = 100

        assert super_len(CustomFile()) == 100
        mock_fstat.assert_called_once_with(123)


def test_uses_fileno_length_minus_current_position():
    class CustomFile:
        mode = "rb"

        def fileno(self):
            return 123

        def tell(self):
            return 40

    with patch("requests.utils.os.fstat") as mock_fstat:
        mock_fstat.return_value.st_size = 100

        assert super_len(CustomFile()) == 60




























































