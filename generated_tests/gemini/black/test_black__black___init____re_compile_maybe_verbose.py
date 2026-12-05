import re
from typing import Pattern
import pytest

from black import re_compile_maybe_verbose


def test_normal_regex() -> None:
    """Test compiling a regular expression without newlines (standard mode)."""
    regex_str = r"abc\d+"
    compiled = re_compile_maybe_verbose(regex_str)
    
    assert isinstance(compiled, Pattern)
    assert compiled.match("abc123") is not None
    assert compiled.match("abc 123") is None  # Should not ignore whitespace


def test_verbose_regex_with_newlines() -> None:
    """Test compiling a regular expression with newlines (verbose mode enabled)."""
    # In verbose mode (?x), whitespace and comments are ignored unless escaped.
    regex_str = r"""
        a      # match a
        b      # match b
        c      # match c
    """
    compiled = re_compile_maybe_verbose(regex_str)
    
    assert isinstance(compiled, Pattern)
    # The compiled regex should ignore spaces and comments due to (?x)
    assert compiled.match("abc") is not None
    assert compiled.match("a b c") is None


def test_empty_string() -> None:
    """Test compiling an empty regex string."""
    compiled = re_compile_maybe_verbose("")
    
    assert isinstance(compiled, Pattern)
    assert compiled.match("") is not None


def test_empty_string_with_newline() -> None:
    """Test compiling an empty or whitespace-only regex string containing a newline."""
    regex_str = "\n"
    compiled = re_compile_maybe_verbose(regex_str)
    
    assert isinstance(compiled, Pattern)


def test_invalid_regex_syntax() -> None:
    """Test that invalid regex patterns raise re.error."""
    regex_str = "["  # Unmatched bracket
    with pytest.raises(re.error):
        re_compile_maybe_verbose(regex_str)


def test_invalid_regex_syntax_verbose() -> None:
    """Test that invalid regex patterns with newlines raise re.error."""
    regex_str = "[\n"  # Unmatched bracket with a newline
    with pytest.raises(re.error):
        re_compile_maybe_verbose(regex_str)
