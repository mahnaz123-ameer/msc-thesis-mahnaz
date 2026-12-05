import pytest

from black.strings import normalize_fstring_quotes


class FakeLeaf:
    def __init__(self, value):
        self.value = value


def test_triple_double_quote_returns_unchanged():
    middle = FakeLeaf("hello world")
    middles = [middle]

    result_middles, quote = normalize_fstring_quotes(
        '"""', middles, False
    )

    assert result_middles is middles
    assert quote == '"""'
    assert middle.value == "hello world"


def test_single_quote_prefers_double_quote():
    middle = FakeLeaf("hello world")
    middles = [middle]

    result_middles, quote = normalize_fstring_quotes(
        "'", middles, False
    )

    assert result_middles is middles
    assert quote == '"'
    assert middle.value == "hello world"


def test_double_quote_prefers_single_quote_when_no_extra_escaping():
    middle = FakeLeaf("hello world")
    middles = [middle]

    result_middles, quote = normalize_fstring_quotes(
        '"', middles, False
    )

    assert result_middles is middles
    assert quote == '"'


def test_triple_single_quote_converts_to_triple_double_quote():
    middle = FakeLeaf("hello world")
    middles = [middle]

    result_middles, quote = normalize_fstring_quotes(
        "'''", middles, False
    )

    assert result_middles is middles
    assert quote == '"""'


def test_raw_fstring_converts_single_quote_to_double_quote():
    middle = FakeLeaf("hello world")
    middles = [middle]

    result_middles, quote = normalize_fstring_quotes(
        "'", middles, True
    )

    assert result_middles is middles
    assert quote == '"'
    assert middle.value == "hello world"


def test_raw_fstring_keeps_original_quote_if_new_quote_is_unescaped():
    middle = FakeLeaf('value "quoted"')
    middles = [middle]

    result_middles, quote = normalize_fstring_quotes(
        "'", middles, True
    )

    assert result_middles is middles
    assert quote == "'"
    assert middle.value == 'value "quoted"'


def test_raw_fstring_does_not_modify_backslashes():
    middle = FakeLeaf(r"value \'quoted\'")
    middles = [middle]

    result_middles, quote = normalize_fstring_quotes(
        "'", middles, True
    )

    assert result_middles is middles
    assert quote == '"'
    assert middle.value == r"value \'quoted\'"


def test_escaped_new_quote_is_unescaped():
    middle = FakeLeaf(r"value \"quoted\"")
    middles = [middle]

    result_middles, quote = normalize_fstring_quotes(
        '"', middles, False
    )

    assert result_middles is middles
    assert quote == '"'
    assert middle.value == r'value "quoted"'


def test_unescaped_new_quote_causes_backslash_insertion():
    middle = FakeLeaf('value "quoted"')
    middles = [middle]

    result_middles, quote = normalize_fstring_quotes(
        "'", middles, False
    )

    assert result_middles is middles
    assert quote == "'"
    assert middle.value == 'value \\"quoted\\"'


def test_original_quote_escapes_are_removed_when_switching():
    middle = FakeLeaf(r"value \'quoted\'")
    middles = [middle]

    result_middles, quote = normalize_fstring_quotes(
        "'", middles, False
    )

    assert result_middles is middles
    assert quote == '"'
    assert middle.value == r"value 'quoted'"


def test_does_not_switch_when_conversion_requires_more_escaping():
    middle = FakeLeaf('value "quoted" and \'another\'')
    middles = [middle]

    result_middles, quote = normalize_fstring_quotes(
        "'", middles, False
    )

    assert result_middles is middles
    assert quote == "'"


def test_multiple_middle_segments_are_processed():
    first = FakeLeaf("hello ")
    second = FakeLeaf("world")
    middles = [first, second]

    result_middles, quote = normalize_fstring_quotes(
        "'", middles, False
    )

    assert result_middles is middles
    assert quote == '"'
    assert first.value == "hello "
    assert second.value == "world"


def test_empty_middle_segment():
    middle = FakeLeaf("")
    middles = [middle]

    result_middles, quote = normalize_fstring_quotes(
        "'", middles, False
    )

    assert result_middles is middles
    assert quote == '"'
    assert middle.value == ""


def test_empty_middle_list_with_triple_single_quote():
    with pytest.raises(IndexError):
        normalize_fstring_quotes("'''", [], False)


def test_empty_middle_list_with_raw_fstring():
    result_middles, quote = normalize_fstring_quotes(
        "'", [], True
    )

    assert result_middles == []
    assert quote == '"'


def test_empty_middle_list_with_triple_double_quote():
    result_middles, quote = normalize_fstring_quotes(
        '"""', [], False
    )

    assert result_middles == []
    assert quote == '"""'


def test_multiple_segments_preserve_original_list_identity():
    middles = [FakeLeaf("first"), FakeLeaf("second")]

    result_middles, _ = normalize_fstring_quotes(
        "'", middles, False
    )

    assert result_middles is middles


def test_raw_fstring_with_escaped_new_quote_can_convert():
    middle = FakeLeaf(r'value \"quoted\"')
    middles = [middle]

    result_middles, quote = normalize_fstring_quotes(
        "'", middles, True
    )

    assert result_middles is middles
    assert quote == '"'
    assert middle.value == r'value \"quoted\"'


def test_invalid_quote_string_uses_double_quote_as_target():
    middle = FakeLeaf("hello world")
    middles = [middle]

    result_middles, quote = normalize_fstring_quotes(
        "`", middles, False
    )

    assert result_middles is middles
    assert quote == '"'


def test_non_string_middle_value_raises_attribute_error():
    middle = FakeLeaf(None)

    with pytest.raises(AttributeError):
        normalize_fstring_quotes("'", [middle], False)


def test_middle_without_value_attribute_raises_attribute_error():
    with pytest.raises(AttributeError):
        normalize_fstring_quotes("'", [object()], False)


def test_triple_quote_conversion_handles_ending_unescaped_quote():
    middle = FakeLeaf('hello"')
    middles = [middle]

    result_middles, quote = normalize_fstring_quotes(
        "'''", middles, False
    )

    assert result_middles is middles
    assert quote == '"""'
    assert middle.value == 'hello\\"'
