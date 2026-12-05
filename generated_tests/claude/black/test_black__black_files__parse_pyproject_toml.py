import pytest

from black.files import parse_pyproject_toml


def _write(tmp_path, text):
    p = tmp_path / "pyproject.toml"
    p.write_text(text, encoding="utf-8")
    return str(p)


def test_basic_tool_black_section(tmp_path):
    path = _write(tmp_path, "[tool.black]\nline-length = 100\n")
    config = parse_pyproject_toml(path)
    assert config["line_length"] == 100


def test_dashes_converted_to_underscores(tmp_path):
    path = _write(
        tmp_path,
        "[tool.black]\nskip-string-normalization = true\nskip-magic-trailing-comma = false\n",
    )
    config = parse_pyproject_toml(path)
    assert config["skip_string_normalization"] is True
    assert config["skip_magic_trailing_comma"] is False


def test_double_dash_prefix_removed(tmp_path):
    path = _write(tmp_path, '[tool.black]\n"--line-length" = 79\n')
    config = parse_pyproject_toml(path)
    assert config == {"line_length": 79} or config.get("line_length") == 79


def test_no_tool_section_returns_empty(tmp_path):
    path = _write(tmp_path, '[project]\nname = "x"\n')
    assert parse_pyproject_toml(path) == {}


def test_empty_file_returns_empty(tmp_path):
    path = _write(tmp_path, "")
    assert parse_pyproject_toml(path) == {}


def test_other_tool_section_ignored(tmp_path):
    path = _write(tmp_path, "[tool.isort]\nprofile = 'black'\n")
    assert parse_pyproject_toml(path) == {}


def test_target_version_explicit_kept(tmp_path):
    path = _write(
        tmp_path,
        '[project]\nrequires-python = ">=3.8"\n[tool.black]\ntarget-version = ["py311"]\n',
    )
    config = parse_pyproject_toml(path)
    assert config["target_version"] == ["py311"]


def test_target_version_inferred_from_requires_python(tmp_path):
    path = _write(tmp_path, '[project]\nrequires-python = ">=3.10"\n')
    config = parse_pyproject_toml(path)
    assert "target_version" in config
    assert "py310" in config["target_version"]
    assert "py39" not in config["target_version"]
    assert all(v == v.lower() for v in config["target_version"])


def test_target_version_exact_inferred(tmp_path):
    path = _write(tmp_path, '[project]\nrequires-python = "==3.9"\n')
    config = parse_pyproject_toml(path)
    assert config["target_version"] == ["py39"]


def test_invalid_requires_python_no_target_version(tmp_path):
    path = _write(tmp_path, '[project]\nrequires-python = "garbage"\n[tool.black]\nline-length = 88\n')
    config = parse_pyproject_toml(path)
    assert "target_version" not in config
    assert config["line_length"] == 88


def test_tool_black_not_table_raises(tmp_path):
    path = _write(tmp_path, '[tool]\nblack = "oops"\n')
    with pytest.raises(ValueError, match="must be a table"):
        parse_pyproject_toml(path)


def test_invalid_toml_raises(tmp_path):
    path = _write(tmp_path, "[tool.black\nline-length = \n")
    with pytest.raises(Exception):
        parse_pyproject_toml(path)


def test_missing_file_raises(tmp_path):
    with pytest.raises((FileNotFoundError, OSError)):
        parse_pyproject_toml(str(tmp_path / "nope.toml"))


def test_list_values_preserved(tmp_path):
    path = _write(tmp_path, '[tool.black]\ninclude = "\\\\.pyi?$"\nextend-exclude = "foo"\n')
    config = parse_pyproject_toml(path)
    assert config["include"] == "\\.pyi?$"
    assert config["extend_exclude"] == "foo"
