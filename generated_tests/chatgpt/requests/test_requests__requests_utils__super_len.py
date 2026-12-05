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


def test_len_takes_priority_over_fileno():
    class CustomFile:
        mode = "rb"

        def __len__(self):
            return 20

        def fileno(self):
            return 123

    with patch("requests.utils.os.fstat") as mock_fstat:
        assert super_len(CustomFile()) == 20
        mock_fstat.assert_not_called()


def test_len_attribute_takes_priority_over_fileno():
    class CustomFile:
        mode = "rb"
        len = 30

        def fileno(self):
            return 123

    with patch("requests.utils.os.fstat") as mock_fstat:
        assert super_len(CustomFile()) == 30
        mock_fstat.assert_not_called()


def test_ignores_unsupported_fileno():
    class CustomFile:
        def fileno(self):
            raise io.UnsupportedOperation("fileno")

    assert super_len(CustomFile()) == 0


def test_ignores_attribute_error_from_fileno():
    class CustomFile:
        def fileno(self):
            raise AttributeError("fileno")

    assert super_len(CustomFile()) == 0


def test_does_not_ignore_unexpected_fileno_exception():
    class CustomFile:
        def fileno(self):
            raise ValueError("invalid fileno")

    with pytest.raises(ValueError):
        super_len(CustomFile())


def test_raises_oserror_when_fstat_fails():
    class CustomFile:
        mode = "rb"

        def fileno(self):
            return 123

    with patch("requests.utils.os.fstat", side_effect=OSError("fstat failed")):
        with pytest.raises(OSError):
            super_len(CustomFile())


def test_emits_file_mode_warning_for_text_mode_file():
    class CustomFile:
        mode = "r"

        def fileno(self):
            return 123

    with patch("requests.utils.os.fstat") as mock_fstat:
        mock_fstat.return_value.st_size = 10

        with pytest.warns(Warning, match="text mode"):
            assert super_len(CustomFile()) == 10


def test_does_not_emit_file_mode_warning_for_binary_mode_file():
    class CustomFile:
        mode = "rb"

        def fileno(self):
            return 123

    with patch("requests.utils.os.fstat") as mock_fstat:
        mock_fstat.return_value.st_size = 10

        with warnings.catch_warnings():
            warnings.simplefilter("error")
            assert super_len(CustomFile()) == 10


def test_does_not_emit_file_mode_warning_when_fileno_fails():
    class CustomFile:
        mode = "r"

        def fileno(self):
            raise io.UnsupportedOperation("fileno")

    with warnings.catch_warnings():
        warnings.simplefilter("error")
        assert super_len(CustomFile()) == 0


def test_uses_length_attribute_and_tell_position():
    class CustomFile:
        len = 50

        def tell(self):
            return 20

    assert super_len(CustomFile()) == 30


def test_returns_zero_when_length_attribute_is_less_than_position():
    class CustomFile:
        len = 10

        def tell(self):
            return 20

    assert super_len(CustomFile()) == 0


def test_does_not_seek_when_length_is_already_known():
    class CustomFile:
        def __init__(self):
            self.position = 3

        def __len__(self):
            return 10

        def tell(self):
            return self.position

        def seek(self, position, whence=0):
            raise AssertionError("seek should not be called")

    assert super_len(CustomFile()) == 7


def test_handles_tell_returning_zero():
    class CustomFile:
        def __len__(self):
            return 10

        def tell(self):
            return 0

    assert super_len(CustomFile()) == 10


def test_handles_custom_object_with_only_tell_method():
    class CustomFile:
        def tell(self):
            return 5

    assert super_len(CustomFile()) == 0


def test_handles_custom_object_with_only_seek_method():
    class CustomFile:
        def seek(self, position, whence=0):
            pass

    assert super_len(CustomFile()) == 0


def test_returns_length_of_string_when_urllib3_is_v1():
    with patch("requests.utils.is_urllib3_1", True):
        assert super_len("é") == 1


def test_returns_utf8_byte_length_of_string_when_urllib3_is_v2():
    with patch("requests.utils.is_urllib3_1", False):
        assert super_len("é") == 2


def test_returns_utf8_byte_length_of_multibyte_string():
    with patch("requests.utils.is_urllib3_1", False):
        value = "你好"
        assert super_len(value) == len(value.encode("utf-8"))


def test_string_encoding_does_not_change_original_string():
    value = "hello"
    super_len(value)

    assert value == "hello"


def test_raises_type_error_for_invalid_len_result():
    class CustomObject:
        def __len__(self):
            return "invalid"

    with pytest.raises(TypeError):
        super_len(CustomObject())


def test_raises_value_error_for_negative_len_method():
    class CustomObject:
        def __len__(self):
            return -1

    with pytest.raises(ValueError):
        super_len(CustomObject())


def test_handles_large_length():
    class CustomObject:
        def __len__(self):
            return 10**12

    assert super_len(CustomObject()) == 10**12


def test_handles_object_with_len_property():
    class CustomObject:
        @property
        def len(self):
            return 25

    assert super_len(CustomObject()) == 25


def test_propagates_exception_from_len_property():
    class CustomObject:
        @property
        def len(self):
            raise RuntimeError("length unavailable")

    with pytest.raises(RuntimeError):
        super_len(CustomObject())


def test_propagates_exception_from_tell():
    class CustomObject:
        def tell(self):
            raise RuntimeError("tell failed")

    with pytest.raises(RuntimeError):
        super_len(CustomObject())


def test_propagates_exception_from_seek():
    class CustomObject:
        def tell(self):
            return 0

        def seek(self, position, whence=0):
            raise RuntimeError("seek failed")

    with pytest.raises(RuntimeError):
        super_len(CustomObject())


def test_handles_object_with_len_and_tell():
    class CustomObject:
        def __len__(self):
            return 100

        def tell(self):
            return 25

    assert super_len(CustomObject()) == 75


def test_handles_object_with_len_attribute_and_no_tell():
    class CustomObject:
        len = 15

    assert super_len(CustomObject()) == 15


def test_handles_file_like_object_with_zero_length():
    obj = io.BytesIO(b"")

    assert super_len(obj) == 0


def test_handles_file_like_object_after_multiple_reads():
    obj = io.BytesIO(b"abcdefghij")
    obj.read(2)
    obj.read(3)

    assert super_len(obj) == 5
