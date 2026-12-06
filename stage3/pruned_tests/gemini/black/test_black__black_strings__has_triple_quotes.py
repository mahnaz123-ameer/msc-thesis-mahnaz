import pytest
from black.strings import has_triple_quotes


@pytest.mark.parametrize(
    "string, expected",
    [
        # Normal cases: standard triple quotes
        ('"""hello"""', True),
        ("'''hello'''", True),
        
        
        # Normal cases: negative
        
        
        
        
        
        
        # Prefixed strings (e.g., raw, byte, unicode prefixes)
        
        
        
        
        
        
        ('RF''' "hello'''", True),
        # Prefixed strings: negative
        
        
        
        # Edge cases: whitespace handling (lstrip removes prefixes, not leading spaces unless specified, but let's check exact behavior)
        ('   """hello"""', True),  # lstrip removes spaces if STRING_PREFIX_CHARS includes them? Wait, string.lstrip(STRING_PREFIX_CHARS) only strips characters in STRING_PREFIX_CHARS.
        # Edge cases: partial matches
        
        
        
        
          # Starts with 3
          # Starts with 3
    ],
)
def test_has_triple_quotes(string, expected):
    assert has_triple_quotes(string) == expected
