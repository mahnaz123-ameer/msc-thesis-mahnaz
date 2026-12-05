import pytest

from black.trans import iter_fexpr_spans


def test_empty_string():
    assert list(iter_fexpr_spans("")) == []


def test_string_without_braces():
    assert list(iter_fexpr_spans("hello world")) == []


def test_single_expression():
    s = "f'{name}'"
    assert list(iter_fexpr_spans(s)) == [(2, 8)]


def test_expression_with_whitespace():
    s = "f'{ name + age }'"
    assert list(iter_fexpr_spans(s)) == [(2, 16)]


def test_multiple_expressions():
    s = "f'{name} is {age} years old'"
    assert list(iter_fexpr_spans(s)) == [(2, 8), (12, 17)]


def test_expression_at_start():
    s = "{value} text"
    assert list(iter_fexpr_spans(s)) == [(0, 7)]


def test_expression_at_end():
    s = "text {value}"
    assert list(iter_fexpr_spans(s)) == [(5, 12)]


def test_adjacent_expressions():
    s = "f'{a}{b}{c}'"
    assert list(iter_fexpr_spans(s)) == [(2, 5), (5, 8), (8, 11)]


def test_nested_braces():
    s = "f'{func({1: 2})}'"
    assert list(iter_fexpr_spans(s)) == [(2, 16)]


def test_multiple_nested_braces():
    s = "f'{func({\"key\": {\"nested\": 1}})}'"
    assert list(iter_fexpr_spans(s)) == [(2, 32)]


def test_nested_braces_yield_only_outermost_span():
    s = "{outer {inner} outer}"
    assert list(iter_fexpr_spans(s)) == [(0, 21)]


def test_escaped_opening_braces():
    s = "f'{{literal}}'"
    assert list(iter_fexpr_spans(s)) == []


def test_escaped_braces_before_expression():
    s = "f'{{literal}} {value}'"
    assert list(iter_fexpr_spans(s)) == [(14, 21)]


def test_escaped_braces_after_expression():
    s = "f'{value} {{literal}}'"
    assert list(iter_fexpr_spans(s)) == [(2, 9)]


def test_multiple_escaped_brace_pairs():
    s = "f'{{first}} {{second}}'"
    assert list(iter_fexpr_spans(s)) == []


def test_unmatched_closing_brace_is_ignored():
    s = "f'value}'"
    assert list(iter_fexpr_spans(s)) == []


def test_unmatched_opening_brace_produces_no_span():
    s = "f'{value'"
    assert list(iter_fexpr_spans(s)) == []


def test_extra_closing_braces_are_ignored():
    s = "f'{value}}}'"
    assert list(iter_fexpr_spans(s)) == [(2, 9)]


def test_multiple_unmatched_opening_braces():
    s = "{{{"
    assert list(iter_fexpr_spans(s)) == []


def test_multiple_unmatched_closing_braces():
    s = "}}}"
    assert list(iter_fexpr_spans(s)) == []


def test_empty_expression():
    s = "f'{}'"
    assert list(iter_fexpr_spans(s)) == [(2, 4)]


def test_expression_with_only_whitespace():
    s = "f'{   }'"
    assert list(iter_fexpr_spans(s)) == [(2, 7)]


def test_expression_containing_single_quoted_string():
    s = """f"{'hello'}" """
    assert list(iter_fexpr_spans(s)) == [(2, 11)]


def test_expression_containing_double_quoted_string():
    s = """f'{"hello"}'"""
    assert list(iter_fexpr_spans(s)) == [(2, 11)]


def test_expression_containing_string_with_braces():
    s = """f'{"{not an expression}"}'"""
    assert list(iter_fexpr_spans(s)) == [(2, 25)]


def test_expression_containing_string_with_single_quote():
    s = """f'{"it's a test"}'"""
    assert list(iter_fexpr_spans(s)) == [(2, 18)]


def test_expression_containing_empty_string():
    s = """f'{func("")}'"""
    assert list(iter_fexpr_spans(s)) == [(2, 12)]


def test_expression_containing_triple_single_quoted_string():
    s = "f'{" + "'''hello {world}'''" + "}'"
    assert list(iter_fexpr_spans(s)) == [(2, len(s))]


def test_expression_containing_triple_double_quoted_string():
    s = "f'{" + '"""hello {world}"""' + "}'"
    assert list(iter_fexpr_spans(s)) == [(2, len(s))]


def test_expression_with_list_literal():
    s = "f'{[1, 2, 3]}'"
    assert list(iter_fexpr_spans(s)) == [(2, 13)]


def test_expression_with_tuple_literal():
    s = "f'{(1, 2, 3)}'"
    assert list(iter_fexpr_spans(s)) == [(2, 13)]


def test_expression_with_dictionary_literal():
    s = """f'{"key": "value"}'"""
    assert list(iter_fexpr_spans(s)) == [(2, 18)]


def test_expression_with_function_call():
    s = "f'{max(a, b)}'"
    assert list(iter_fexpr_spans(s)) == [(2, 13)]


def test_expression_with_format_specifier():
    s = "f'{value:.2f}'"
    assert list(iter_fexpr_spans(s)) == [(2, 13)]


def test_expression_with_conversion():
    s = "f'{value!r}'"
    assert list(iter_fexpr_spans(s)) == [(2, 11)]


def test_expression_with_debug_syntax():
    s = "f'{value=}'"
    assert list(iter_fexpr_spans(s)) == [(2, 10)]


def test_expression_with_multiline_content():
    s = "f'{(\n    value + 1\n)}'"
    assert list(iter_fexpr_spans(s)) == [(2, 20)]


def test_expression_with_unicode_characters():
    s = "f'{名前} привет {世界}'"
    assert list(iter_fexpr_spans(s)) == [(2, 6), (14, 18)]


def test_non_f_string_with_braces():
    s = "ordinary {text} string"
    assert list(iter_fexpr_spans(s)) == [(9, 15)]


def test_nested_unmatched_opening_brace():
    s = "f'{func({value})'"
    assert list(iter_fexpr_spans(s)) == []


def test_unmatched_nested_closing_brace():
    s = "f'{func(value}}'"
    assert list(iter_fexpr_spans(s)) == [(2, 16)]


def test_expression_with_unterminated_string():
    s = """f'{func("hello)}'"""
    assert list(iter_fexpr_spans(s)) == []


def test_expression_with_unterminated_triple_quoted_string():
    s = """f'{func(\"\"\"hello)}'"""
    assert list(iter_fexpr_spans(s)) == []


def test_expression_span_is_half_open():
    s = "f'{x}'"
    spans = list(iter_fexpr_spans(s))

    assert spans == [(2, 5)]
    start, end = spans[0]
    assert s[start] == "{"
    assert s[end - 1] == "}"


def test_expression_spans_are_ordered():
    s = "f'{a} and {b} and {c}'"
    spans = list(iter_fexpr_spans(s))

    assert spans == sorted(spans)
    assert len(spans) == 3


def test_generator_is_lazy():
    result = iter_fexpr_spans("f'{a}{b}'")

    assert iter(result) is result
    assert next(result) == (2, 5)
    assert next(result) == (5, 8)

    with pytest.raises(StopIteration):
        next(result)


def test_non_string_input_none():
    with pytest.raises(TypeError):
        list(iter_fexpr_spans(None))


def test_non_string_input_integer():
    with pytest.raises(TypeError):
        list(iter_fexpr_spans(123))


def test_non_string_input_list():
    with pytest.raises(TypeError):
        list(iter_fexpr_spans(["{value}"]))


def test_non_string_input_bytes():
    with pytest.raises(TypeError):
        list(iter_fexpr_spans(b"{value}"))


def test_string_subclass_is_supported():
    class CustomString(str):
        pass

    s = CustomString("f'{value}'")
    assert list(iter_fexpr_spans(s)) == [(2, 9)]


def test_only_complete_outermost_expressions_are_yielded():
    s = "{first} {second {nested}"
    assert list(iter_fexpr_spans(s)) == [(0, 7)]
