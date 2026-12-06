import pytest
from black.files import parse_pyproject_toml


def test_parse_pyproject_toml_basic(tmp_path):
    cfg = tmp_path / "pyproject.toml"
    cfg.write_text('[tool.black]\nline-length = 100\nskip-string-normalization = true\n')
    parsed = parse_pyproject_toml(str(cfg))
    assert parsed["line_length"] == 100
    assert parsed["skip_string_normalization"] is True


def test_parse_pyproject_toml_infers_target_version(tmp_path):
    cfg = tmp_path / "pyproject.toml"
    cfg.write_text('[project]\nrequires-python = "==3.11"\n[tool.black]\nline-length = 88\n')
    parsed = parse_pyproject_toml(str(cfg))
    assert parsed["target_version"] == ["py311"]


def test_parse_pyproject_toml_explicit_target_version_preserved(tmp_path):
    cfg = tmp_path / "pyproject.toml"
    cfg.write_text('[project]\nrequires-python = "==3.11"\n[tool.black]\ntarget-version = ["py310"]\n')
    parsed = parse_pyproject_toml(str(cfg))
    assert parsed["target_version"] == ["py310"]


def test_parse_pyproject_toml_empty_tool_black(tmp_path):
    cfg = tmp_path / "pyproject.toml"
    cfg.write_text('[project]\nname = "demo"\n')
    assert parse_pyproject_toml(str(cfg)) == {}


def test_parse_pyproject_toml_non_table_tool_black_raises(tmp_path):
    cfg = tmp_path / "pyproject.toml"
    cfg.write_text('[tool]\nblack = "invalid"\n')
    with pytest.raises(ValueError, match="must be a table"):
        parse_pyproject_toml(str(cfg))


def test_parse_pyproject_toml_missing_file_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        parse_pyproject_toml(str(tmp_path / "nonexistent.toml"))
