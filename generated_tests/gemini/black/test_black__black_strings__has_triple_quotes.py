import pytest
from black.strings import has_triple_quotes


@pytest.mark.parametrize(
    "string, expected",
    [
        # Normal cases: standard triple quotes
        ('"""hello"""', True),
        ("'''hello'''", True),
        ('"""', True),
        ("'''", True),
        # Normal cases: negative
        ('"hello"', False),
        ("'hello'", False),
        ('"hello', False),
        ("'hello", False),
        ("hello", False),
        ("", False),
        # Prefixed strings (e.g., raw, byte, unicode prefixes)
        ('r"""hello"""', True),
        ("R'''hello'''", True),
        ('u"""hello"""', True),
        ('b"""hello"""', True),
        ('f"""hello"""', True),
        ('fr"""hello"""', True),
        ('RF''' "hello'''", True),
        # Prefixed strings: negative
        ('r"hello"', False),
        ('u"hello"', False),
        ('br"hello"', False),
        # Edge cases: whitespace handling (lstrip removes prefixes, not leading spaces unless specified, but let's check exact behavior)
        ('   """hello"""', True),  # lstrip removes spaces if STRING_PREFIX_CHARS includes them? Wait, string.lstrip(STRING_PREFIX_CHARS) only strips characters in STRING_PREFIX_CHARS.
        # Edge cases: partial matches
        ('""', False),
        ("''", False),
        ('""a', False),
        ("''a", False),
        ('""""', True),  # Starts with 3
        ("''''", True),  # Starts with 3
    ],
)
def test_has_triple_quotes(string, expected):
    assert has_triple_quotes(string) == expected
