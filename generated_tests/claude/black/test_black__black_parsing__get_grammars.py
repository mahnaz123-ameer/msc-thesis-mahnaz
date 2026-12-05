import pytest

from blib2to3 import pygram
from black.mode import VERSION_TO_FEATURES, Feature, TargetVersion

from black.parsing import get_grammars


ASYNC_KW = pygram.python_grammar_async_keywords
PLAIN = pygram.python_grammar
SOFT_KW = pygram.python_grammar_soft_keywords

PY3_0_TO_3_6 = [TargetVersion.PY33, TargetVersion.PY34, TargetVersion.PY35, TargetVersion.PY36]
PY3_7_TO_3_9 = [TargetVersion.PY37, TargetVersion.PY38, TargetVersion.PY39]
PY3_10_PLUS = [v for v in TargetVersion if Feature.PATTERN_MATCHING in VERSION_TO_FEATURES[v]]


# ---------- No target versions ----------

def test_empty_set_returns_all_grammars_in_order():
    assert get_grammars(set()) == [ASYNC_KW, PLAIN, SOFT_KW]


def test_empty_set_returns_grammar_objects_by_identity():
    result = get_grammars(set())
    assert result[0] is ASYNC_KW
    assert result[1] is PLAIN
    assert result[2] is SOFT_KW


def test_empty_set_returns_new_list_each_call():
    a = get_grammars(set())
    b = get_grammars(set())
    assert a == b
    assert a is not b


def test_mutating_result_does_not_affect_later_calls():
    get_grammars(set()).clear()
    assert len(get_grammars(set())) == 3


# ---------- Single target versions ----------

@pytest.mark.parametrize("version", PY3_0_TO_3_6)
def test_old_versions_use_plain_grammar(version):
    assert get_grammars({version}) == [PLAIN]


@pytest.mark.parametrize("version", PY3_7_TO_3_9)
def test_async_keyword_versions_use_async_keywords_grammar(version):
    assert get_grammars({version}) == [ASYNC_KW]


@pytest.mark.parametrize("version", PY3_10_PLUS)
def test_pattern_matching_versions_use_soft_keywords_grammar(version):
    assert get_grammars({version}) == [SOFT_KW]


def test_py310_is_pattern_matching_version():
    assert TargetVersion.PY310 in PY3_10_PLUS


# ---------- Mixed target versions ----------

def test_all_old_versions():
    assert get_grammars(set(PY3_0_TO_3_6)) == [PLAIN]


def test_all_async_keyword_versions():
    assert get_grammars(set(PY3_7_TO_3_9)) == [ASYNC_KW]


def test_all_pattern_matching_versions():
    assert get_grammars(set(PY3_10_PLUS)) == [SOFT_KW]


def test_py36_and_py37_try_async_keywords_first():
    assert get_grammars({TargetVersion.PY36, TargetVersion.PY37}) == [ASYNC_KW, PLAIN]


def test_py37_and_py310():
    assert get_grammars({TargetVersion.PY37, TargetVersion.PY310}) == [ASYNC_KW, SOFT_KW]


def test_py36_and_py310():
    assert get_grammars({TargetVersion.PY36, TargetVersion.PY310}) == [
        ASYNC_KW,
        PLAIN,
        SOFT_KW,
    ]


def test_py36_py37_py310():
    versions = {TargetVersion.PY36, TargetVersion.PY37, TargetVersion.PY310}
    assert get_grammars(versions) == [ASYNC_KW, PLAIN, SOFT_KW]


def test_every_target_version_equals_empty_set_result():
    assert get_grammars(set(TargetVersion)) == get_grammars(set())


def test_py39_and_py311():
    assert get_grammars({TargetVersion.PY39, TargetVersion.PY311}) == [ASYNC_KW, SOFT_KW]


def test_two_old_versions_and_newest():
    newest = max(TargetVersion, key=lambda v: v.value)
    assert get_grammars({TargetVersion.PY33, TargetVersion.PY35, newest}) == [
        ASYNC_KW,
        PLAIN,
        SOFT_KW,
    ]


# ---------- Properties over all combinations ----------

def test_every_single_version_yields_exactly_one_grammar():
    for version in TargetVersion:
        assert len(get_grammars({version})) == 1, version


def test_result_never_empty_for_any_pair():
    versions = list(TargetVersion)
    for a in versions:
        for b in versions:
            assert get_grammars({a, b}), (a, b)


def test_result_order_is_always_async_plain_soft():
    order = [ASYNC_KW, PLAIN, SOFT_KW]
    versions = list(TargetVersion)
    for a in versions:
        for b in versions:
            result = get_grammars({a, b})
            positions = [order.index(g) for g in result]
            assert positions == sorted(positions), (a, b)


def test_no_duplicates_in_result():
    versions = list(TargetVersion)
    for a in versions:
        for b in versions:
            result = get_grammars({a, b})
            assert len(result) == len({id(g) for g in result}), (a, b)


def test_soft_keywords_included_iff_any_pattern_matching_version():
    versions = list(TargetVersion)
    for a in versions:
        for b in versions:
            has_pm = a in PY3_10_PLUS or b in PY3_10_PLUS
            assert (SOFT_KW in get_grammars({a, b})) is has_pm, (a, b)


def test_plain_included_iff_any_old_version():
    versions = list(TargetVersion)
    for a in versions:
        for b in versions:
            has_old = a in PY3_0_TO_3_6 or b in PY3_0_TO_3_6
            assert (PLAIN in get_grammars({a, b})) is has_old, (a, b)


def test_input_set_not_modified():
    versions = {TargetVersion.PY36, TargetVersion.PY310}
    get_grammars(versions)
    assert versions == {TargetVersion.PY36, TargetVersion.PY310}


def test_returns_list():
    assert isinstance(get_grammars({TargetVersion.PY38}), list)


# ---------- Grammars behave as expected ----------

def test_soft_keywords_grammar_knows_match_keyword():
    assert "match" in SOFT_KW.soft_keywords


def test_async_keywords_grammar_treats_async_as_keyword():
    assert ASYNC_KW.async_keywords is True
    assert PLAIN.async_keywords is False


# ---------- Invalid inputs ----------

def test_unknown_version_raises():
    with pytest.raises((KeyError, TypeError)):
        get_grammars({"PY99"})


def test_integer_version_raises():
    with pytest.raises((KeyError, TypeError)):
        get_grammars({310})


def test_non_iterable_truthy_input_raises_type_error():
    with pytest.raises(TypeError):
        get_grammars(5)


def test_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        get_grammars()


# ---------- Parametrized table ----------

@pytest.mark.parametrize(
    "versions, expected",
    [
        (set(), [ASYNC_KW, PLAIN, SOFT_KW]),
        ({TargetVersion.PY33}, [PLAIN]),
        ({TargetVersion.PY38}, [ASYNC_KW]),
        ({TargetVersion.PY312}, [SOFT_KW]),
        ({TargetVersion.PY35, TargetVersion.PY39}, [ASYNC_KW, PLAIN]),
        ({TargetVersion.PY38, TargetVersion.PY312}, [ASYNC_KW, SOFT_KW]),
        ({TargetVersion.PY310, TargetVersion.PY312}, [SOFT_KW]),
        ({TargetVersion.PY34, TargetVersion.PY311}, [ASYNC_KW, PLAIN, SOFT_KW]),
    ],
)
def test_grammar_table(versions, expected):
    assert get_grammars(versions) == expected
