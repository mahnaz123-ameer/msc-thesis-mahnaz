from collections.abc import Iterator

import pytest

from black.trans import iter_fexpr_spans


def spans(s):
    return list(iter_fexpr_spans(s))


def exprs(s):
    return [s[a:b] for a, b in iter_fexpr_spans(s)]


# ---------- Basic expressions ----------

def test_single_expression():
    assert spans("{x}") == [(0, 3)]


def test_expression_inside_fstring_literal():
    s = 'f"hello {name}!"'
    assert spans(s) == [(8, 14)]
    assert exprs(s) == ["{name}"]


def test_multiple_expressions():
    assert exprs("{a} and {b} and {c}") == ["{a}", "{b}", "{c}"]


def test_adjacent_expressions():
    assert spans("{a}{b}") == [(0, 3), (3, 6)]


def test_expression_with_format_spec():
    assert exprs("{x:>10}") == ["{x:>10}"]


def test_expression_with_conversion():
    assert exprs("{x!r}") == ["{x!r}"]


def test_self_documenting_expression():
    assert exprs("{x=}") == ["{x=}"]


def test_empty_braces():
    assert spans("{}") == [(0, 2)]


def test_spans_are_half_open():
    s = "ab{cd}ef"
    (start, end), = spans(s)
    assert s[start] == "{"
    assert s[end - 1] == "}"
    assert end == 6


# ---------- No expressions ----------

def test_empty_string():
    assert spans("") == []


def test_plain_text():
    assert spans("just text") == []


def test_escaped_braces_are_ignored():
    assert spans("{{not an expr}}") == []


def test_escaped_open_brace_then_expression():
    assert exprs("{{{x}}}") == ["{x}"]


def test_escaped_braces_around_expression():
    assert exprs("{{ {x} }}") == ["{x}"]


def test_lone_closing_brace_ignored():
    assert spans("a } b") == []


def test_closing_brace_before_expression_ignored():
    assert exprs("} {x}") == ["{x}"]


# ---------- Nesting ----------

def test_nested_format_spec_is_one_span():
    assert exprs("{x:{width}}") == ["{x:{width}}"]


def test_deeply_nested_braces():
    assert exprs("{a:{b:{c}}}") == ["{a:{b:{c}}}"]


def test_dict_literal_inside_expression():
    s = "{ {'a': 1}['a'] }"
    assert exprs(s) == [s]


def test_double_open_brace_inside_expression_is_not_escape():
    s = "{ {{1}} }"
    assert exprs(s) == [s]


def test_set_comprehension_inside_expression():
    s = "{ {x for x in y} }"
    assert exprs(s) == [s]


# ---------- Strings inside expressions ----------

def test_single_quoted_string_with_closing_brace():
    s = "{'}'}"
    assert exprs(s) == [s]


def test_double_quoted_string_with_braces():
    s = '{"{}"}'
    assert exprs(s) == [s]


def test_triple_single_quoted_string_with_braces():
    s = "{'''}{'''}"
    assert exprs(s) == [s]


def test_triple_double_quoted_string_with_braces():
    s = '{"""} " {"""}'
    assert exprs(s) == [s]


def test_other_quote_inside_string_is_ignored():
    s = "{\"it's\"}"
    assert exprs(s) == [s]


def test_quotes_outside_expression_are_not_special():
    assert exprs("it's {x} \"ok\"") == ["{x}"]


def test_string_in_expression_followed_by_more_expressions():
    assert exprs("{d['k']} {y}") == ["{d['k']}", "{y}"]


def test_string_method_call_in_expression():
    assert exprs("{', '.join(items)}") == ["{', '.join(items)}"]


# ---------- Invalid / unbalanced input does not crash ----------

def test_unclosed_expression_yields_nothing():
    assert spans("{x") == []


def test_unclosed_expression_after_valid_one():
    assert exprs("{a} {b") == ["{a}"]


def test_unclosed_nested_expression():
    assert spans("{x:{y}") == []


def test_unterminated_string_in_expression():
    assert spans("{'abc}") == []


def test_unterminated_triple_string_in_expression():
    assert spans('{"""abc}') == []


def test_only_open_brace():
    assert spans("{") == []


def test_trailing_open_brace_after_expression():
    assert exprs("{a}{") == ["{a}"]


def test_extra_closing_braces_after_expression():
    assert exprs("{a}}}") == ["{a}"]


# ---------- Generator behaviour ----------

def test_returns_iterator():
    result = iter_fexpr_spans("{x}")
    assert isinstance(result, Iterator)
    assert iter(result) is result


def test_is_lazy():
    gen = iter_fexpr_spans("{a}{b}")
    assert next(gen) == (0, 3)
    assert next(gen) == (3, 6)
    with pytest.raises(StopIteration):
        next(gen)


def test_spans_are_increasing_and_non_overlapping():
    s = "x{a}y{b:{c}}z{'}'}w"
    result = spans(s)
    for (s1, e1), (s2, e2) in zip(result, result[1:]):
        assert e1 <= s2
    assert all(a < b for a, b in result)


def test_span_values_are_ints():
    (a, b), = spans("{x}")
    assert type(a) is int and type(b) is int


# ---------- Invalid inputs ----------

def test_none_raises_type_error():
    with pytest.raises(TypeError):
        list(iter_fexpr_spans(None))


def test_integer_raises_type_error():
    with pytest.raises(TypeError):
        list(iter_fexpr_spans(123))


def test_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        list(iter_fexpr_spans())


# ---------- Parametrized table ----------

@pytest.mark.parametrize(
    "s, expected",
    [
        ("", []),
        ("{x}", [(0, 3)]),
        ("a{b}c", [(1, 4)]),
        ("{{}}", []),
        ("{{x}}", []),
        ("{x}{{", [(0, 3)]),
        ("{x:{y}}", [(0, 7)]),
        ("{'{'}", [(0, 5)]),
        ("{", []),
        ("}", []),
    ],
)
def test_spans_table(s, expected):
    assert spans(s) == expected
