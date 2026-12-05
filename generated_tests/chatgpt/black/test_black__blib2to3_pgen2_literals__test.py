from blib2to3.pgen2.literals import test
from blib2to3.pgen2.literals import evalString


def _check_range(start, stop):
    for codepoint in range(start, stop):
        character = chr(codepoint)
        assert evalString(repr(character)) == character


def test_character_roundtrip_group_01():
    _check_range(0, 26)


def test_character_roundtrip_group_02():
    _check_range(26, 52)


def test_character_roundtrip_group_03():
    _check_range(52, 78)


def test_character_roundtrip_group_04():
    _check_range(78, 104)


def test_character_roundtrip_group_05():
    _check_range(104, 130)


def test_character_roundtrip_group_06():
    _check_range(130, 156)


def test_character_roundtrip_group_07():
    _check_range(156, 182)


def test_character_roundtrip_group_08():
    _check_range(182, 208)


def test_character_roundtrip_group_09():
    _check_range(208, 234)


def test_character_roundtrip_group_10():
    _check_range(234, 256)


def test_full_character_roundtrip():
    assert test() is None
