import io
import pytest
from rich import print


def test_print_normal():
    # Test normal printing with multiple objects
    output = io.StringIO()
    print("Hello", "World", file=output)
    assert output.getvalue() == "Hello World\n"


def test_print_custom_sep_and_end():
    # Test custom separator and end character
    output = io.StringIO()
    print("A", "B", "C", sep="-", end="!", file=output)
    assert output.getvalue() == "A-B-C!"


def test_print_no_arguments():
    # Test printing with no arguments (should just print the default end)
    output = io.StringIO()
    print(file=output)
    assert output.getvalue() == "\n"


def test_print_flush_parameter():
    # Test that flush parameter is accepted without error
    output = io.StringIO()
    print("Flush test", file=output, flush=True)
    assert output.getvalue() == "Flush test\n"


def test_print_edge_case_empty_strings():
    # Test printing empty strings with custom sep
    output = io.StringIO()
    print("", "", sep="", end="", file=output)
    assert output.getvalue() == ""


def test_print_non_string_objects():
    # Test printing non-string objects like integers and booleans
    output = io.StringIO()
    print(123, True, 45.6, sep=", ", file=output)
    assert output.getvalue() == "123, True, 45.6\n"


def test_print_invalid_file_type():
    # Passing an invalid file object (not a text IO stream supporting write)
    # should raise an AttributeError when Rich tries to call write() on it.
    with pytest.raises(AttributeError):
        print("Test", file=123)  # type: ignore
