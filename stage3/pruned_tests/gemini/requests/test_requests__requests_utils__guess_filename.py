import os
from types import SimpleNamespace
from requests.utils import guess_filename


def test_guess_filename_str_and_bytes():
    assert guess_filename(SimpleNamespace(name="/tmp/dir/report.pdf")) == "report.pdf"
    assert guess_filename(SimpleNamespace(name=b"/tmp/dir/data.bin")) == b"data.bin"
    assert guess_filename(SimpleNamespace(name="plain.txt")) == "plain.txt"


def test_guess_filename_angle_bracket_names_ignored():
    assert guess_filename(SimpleNamespace(name="<stdin>")) is None
    assert guess_filename(SimpleNamespace(name="<fdopen>")) is None


def test_guess_filename_missing_empty_or_non_string():
    assert guess_filename(object()) is None
    assert guess_filename(SimpleNamespace(name=None)) is None
    assert guess_filename(SimpleNamespace(name="")) is None
    assert guess_filename(SimpleNamespace(name=123)) is None
    assert guess_filename(SimpleNamespace(name=os.path.join("a", "b.txt"))) == "b.txt"
