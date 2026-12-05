import io
import pytest

from click.utils import echo


class TrackingStringIO(io.StringIO):
    def __init__(self):
        super().__init__()
        self.flush_count = 0

    def flush(self):
        self.flush_count += 1
        super().flush()


class TrackingBytesIO(io.BytesIO):
    def __init__(self):
        super().__init__()
        self.flush_count = 0

    def flush(self):
        self.flush_count += 1
        super().flush()


def test_echo_string_to_file():
    file = io.StringIO()
    echo("Hello", file=file)
    assert file.getvalue() == "Hello\n"


def test_echo_empty_string():
    file = io.StringIO()
    echo("", file=file)
    assert file.getvalue() == "\n"


def test_echo_none_message():
    file = io.StringIO()
    echo(None, file=file)
    assert file.getvalue() == "\n"


def test_echo_without_newline():
    file = io.StringIO()
    echo("Hello", file=file, nl=False)
    assert file.getvalue() == "Hello"


def test_echo_empty_string_without_newline():
    file = io.StringIO()
    echo("", file=file, nl=False)
    assert file.getvalue() == ""


def test_echo_none_without_newline():
    file = io.StringIO()
    echo(None, file=file, nl=False)
    assert file.getvalue() == ""


def test_echo_converts_integer_to_string():
    file = io.StringIO()
    echo(123, file=file)
    assert file.getvalue() == "123\n"


def test_echo_converts_float_to_string():
    file = io.StringIO()
    echo(3.14, file=file)
    assert file.getvalue() == "3.14\n"


def test_echo_converts_boolean_to_string():
    file = io.StringIO()
    echo(True, file=file)
    assert file.getvalue() == "True\n"


def test_echo_converts_list_to_string():
    file = io.StringIO()
    echo(["a", "b"], file=file)
    assert file.getvalue() == "['a', 'b']\n"


def test_echo_converts_dictionary_to_string():
    file = io.StringIO()
    echo({"key": "value"}, file=file)
    assert file.getvalue() == "{'key': 'value'}\n"


def test_echo_preserves_unicode():
    file = io.StringIO()
    echo("こんにちは 🌍", file=file)
    assert file.getvalue() == "こんにちは 🌍\n"


def test_echo_preserves_newlines_in_message():
    file = io.StringIO()
    echo("first\nsecond", file=file)
    assert file.getvalue() == "first\nsecond\n"


def test_echo_preserves_tabs_in_message():
    file = io.StringIO()
    echo("first\tsecond", file=file)
    assert file.getvalue() == "first\tsecond\n"


def test_echo_writes_bytes_to_binary_file():
    file = TrackingBytesIO()
    echo(b"Hello", file=file)
    assert file.getvalue() == b"Hello\n"


def test_echo_writes_bytes_without_newline():
    file = TrackingBytesIO()
    echo(b"Hello", file=file, nl=False)
    assert file.getvalue() == b"Hello"


def test_echo_writes_empty_bytes_with_newline():
    file = TrackingBytesIO()
    echo(b"", file=file)
    assert file.getvalue() == b"\n"


def test_echo_writes_empty_bytes_without_newline():
    file = TrackingBytesIO()
    echo(b"", file=file, nl=False)
    assert file.getvalue() == b""


def test_echo_writes_bytearray_to_binary_file():
    file = TrackingBytesIO()
    echo(bytearray(b"Hello"), file=file)
    assert file.getvalue() == b"Hello\n"


def test_echo_writes_bytearray_without_newline():
    file = TrackingBytesIO()
    echo(bytearray(b"Hello"), file=file, nl=False)
    assert file.getvalue() == b"Hello"


def test_echo_writes_bytes_to_text_file():
    file = io.StringIO()
    echo(b"Hello", file=file)
    assert file.getvalue() == "Hello\n"


def test_echo_writes_bytearray_to_text_file():
    file = io.StringIO()
    echo(bytearray(b"Hello"), file=file)
    assert file.getvalue() == "Hello\n"


def test_echo_writes_to_custom_file():
    class CustomFile:
        def __init__(self):
            self.output = ""
            self.flush_count = 0

        def write(self, value):
            self.output += value

        def flush(self):
            self.flush_count += 1

    file = CustomFile()
    echo("Hello", file=file)

    assert file.output == "Hello\n"
    assert file.flush_count >= 1


def test_echo_flushes_file_after_writing():
    file = TrackingStringIO()
    echo("Hello", file=file)
    assert file.flush_count == 1


def test_echo_flushes_file_for_empty_message():
    file = TrackingStringIO()
    echo("", file=file)
    assert file.flush_count == 1


def test_echo_flushes_file_for_none_message_without_newline():
    file = TrackingStringIO()
    echo(None, file=file, nl=False)
    assert file.flush_count == 1


def test_echo_flushes_binary_file_after_writing():
    file = TrackingBytesIO()
    echo(b"Hello", file=file)
    assert file.flush_count >= 1


def test_echo_err_argument_does_not_change_explicit_file_output():
    file = io.StringIO()
    echo("Error", file=file, err=True)
    assert file.getvalue() == "Error\n"


def test_echo_color_false_strips_ansi_codes():
    file = io.StringIO()
    echo("\x1b[31mHello\x1b[0m", file=file, color=False)
    assert file.getvalue() == "Hello\n"


def test_echo_color_true_preserves_ansi_codes():
    file = io.StringIO()
    echo("\x1b[31mHello\x1b[0m", file=file, color=True)
    assert file.getvalue() == "\x1b[31mHello\x1b[0m\n"


def test_echo_color_none_uses_default_behavior_for_non_terminal():
    file = io.StringIO()
    echo("\x1b[31mHello\x1b[0m", file=file, color=None)
    assert file.getvalue() == "Hello\n"


def test_echo_strips_multiple_ansi_sequences_when_color_disabled():
    file = io.StringIO()
    echo("\x1b[1mBold\x1b[0m and \x1b[32mGreen\x1b[0m", file=file, color=False)
    assert file.getvalue() == "Bold and Green\n"


def test_echo_does_not_strip_ansi_codes_when_color_enabled():
    file = io.StringIO()
    message = "\x1b[1mBold\x1b[0m"
    echo(message, file=file, color=True)
    assert file.getvalue() == message + "\n"


def test_echo_bytes_are_not_ansi_stripped():
    file = TrackingBytesIO()
    message = b"\x1b[31mHello\x1b[0m"
    echo(message, file=file, color=False)
    assert file.getvalue() == message + b"\n"


def test_echo_no_newline_with_color_disabled():
    file = io.StringIO()
    echo("\x1b[31mHello\x1b[0m", file=file, nl=False, color=False)
    assert file.getvalue() == "Hello"


def test_echo_no_newline_with_color_enabled():
    file = io.StringIO()
    message = "\x1b[31mHello\x1b[0m"
    echo(message, file=file, nl=False, color=True)
    assert file.getvalue() == message


def test_echo_multiple_calls_append_to_file():
    file = io.StringIO()
    echo("first", file=file)
    echo("second", file=file)
    assert file.getvalue() == "first\nsecond\n"


def test_echo_invalid_file_without_write_method_raises_attribute_error():
    with pytest.raises(AttributeError):
        echo("Hello", file=object())


def test_echo_file_write_error_is_propagated():
    class FailingFile:
        def write(self, value):
            raise OSError("write failed")

        def flush(self):
            pass

    with pytest.raises(OSError, match="write failed"):
        echo("Hello", file=FailingFile())


def test_echo_file_flush_error_is_propagated():
    class FailingFlushFile:
        def write(self, value):
            pass

        def flush(self):
            raise OSError("flush failed")

    with pytest.raises(OSError, match="flush failed"):
        echo("Hello", file=FailingFlushFile())


def test_echo_nl_false_does_not_append_newline_to_bytes():
    file = TrackingBytesIO()
    echo(b"data", file=file, nl=False)
    assert file.getvalue() == b"data"


def test_echo_handles_zero_message():
    file = io.StringIO()
    echo(0, file=file)
    assert file.getvalue() == "0\n"


def test_echo_handles_object_with_custom_string_conversion():
    class CustomObject:
        def __str__(self):
            return "custom-value"

    file = io.StringIO()
    echo(CustomObject(), file=file)
    assert file.getvalue() == "custom-value\n"
