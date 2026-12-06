import io
import warnings
from types import SimpleNamespace

import pytest

from requests.utils import super_len


class FileLike:
    def __init__(self, mode="rb", position=0):
        self.mode = mode
        self.position = position

    def fileno(self):
        return 99

    def tell(self):
        return self.position


@pytest.fixture
def fake_fstat(monkeypatch):
    def fstat(fileno):
        assert fileno == 99
        return SimpleNamespace(st_size=10)

    monkeypatch.setattr("requests.utils.os", SimpleNamespace(fstat=fstat))


@pytest.mark.parametrize(
    "value, expected",
    [
        ("hello", 5),
        (b"hello", 5),
        (bytearray(b"abc"), 3),
        ([1, 2], 2),
        ({"a": 1}, 1),
        ("", 0),
        (b"", 0),
        ([], 0),
    ],
)
def test_sized_objects(value, expected):
    assert super_len(value) == expected


def test_unicode_string_uses_utf8_with_urllib3_2(monkeypatch):
    monkeypatch.setattr("requests.utils.is_urllib3_1", False)
    assert super_len("é€😀") == 9


def test_unicode_string_uses_character_count_with_urllib3_1(monkeypatch):
    monkeypatch.setattr("requests.utils.is_urllib3_1", True)
    assert super_len("é€😀") == 3


def test_len_attribute():
    assert super_len(SimpleNamespace(len=7)) == 7


def test_dunder_len_takes_priority_over_len_attribute():
    class Item:
        len = 100

        def __len__(self):
            return 3

    assert super_len(Item()) == 3


def test_bytes_io():
    assert super_len(io.BytesIO(b"hello")) == 5


def test_string_io():
    assert super_len(io.StringIO("hello")) == 5


def test_partially_read_stream_returns_remaining_and_keeps_position():
    stream = io.BytesIO(b"hello")
    stream.read(2)
    assert super_len(stream) == 3
    assert stream.tell() == 2


def test_position_past_end_returns_zero():
    stream = io.BytesIO(b"abc")
    stream.seek(10)
    assert super_len(stream) == 0
    assert stream.tell() == 10


def test_binary_file_uses_fstat_without_warning(fake_fstat):
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        assert super_len(FileLike()) == 10


def test_partially_read_file(fake_fstat):
    assert super_len(FileLike(position=4)) == 6


def test_text_mode_file_warns(fake_fstat):
    with pytest.warns(Warning, match="binary mode|text mode"):
        assert super_len(FileLike(mode="r")) == 10


@pytest.mark.parametrize("error", [io.UnsupportedOperation, AttributeError])
def test_unusable_fileno_returns_zero(error):
    class Item:
        def fileno(self):
            raise error()

    assert super_len(Item()) == 0


def test_tell_error_with_known_length_returns_zero():
    class Item:
        len = 10

        def tell(self):
            raise OSError

    assert super_len(Item()) == 0


def test_tell_error_with_unknown_length_returns_zero():
    class Item:
        def tell(self):
            raise OSError

    assert super_len(Item()) == 0


def test_seek_error_returns_zero():
    class Item:
        def tell(self):
            return 0

        def seek(self, offset, whence=0):
            raise OSError

    assert super_len(Item()) == 0


def test_tell_without_length_or_seek_returns_zero():
    assert super_len(SimpleNamespace(tell=lambda: 5)) == 0


@pytest.mark.parametrize("value", [None, 5, 1.5, object()])
def test_objects_without_length_return_zero(value):
    assert super_len(value) == 0


def test_negative_len_attribute_is_clamped_to_zero():
    assert super_len(SimpleNamespace(len=-5)) == 0


def test_non_numeric_len_attribute_raises_type_error():
    with pytest.raises(TypeError):
        super_len(SimpleNamespace(len="5"))


def test_closed_stream_raises_value_error():
    stream = io.BytesIO(b"abc")
    stream.close()
    with pytest.raises(ValueError):
        super_len(stream)


def test_unencodable_string_raises_error(monkeypatch):
    monkeypatch.setattr("requests.utils.is_urllib3_1", False)
    with pytest.raises(UnicodeEncodeError):
        super_len("\ud800")


def test_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        super_len()
