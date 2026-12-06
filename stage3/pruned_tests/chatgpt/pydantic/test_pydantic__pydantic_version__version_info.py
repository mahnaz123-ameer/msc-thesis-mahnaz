from pydantic.version import version_info
def test_returns_text():
    assert isinstance(version_info(),str)
def test_includes_pydantic_version():
    assert "pydantic version:" in version_info()
def test_includes_core_version():
    assert "pydantic-core version:" in version_info()
def test_includes_python_version():
    assert "python version:" in version_info()
def test_includes_platform():
    assert "platform:" in version_info()
def test_includes_related_packages():
    assert "related packages:" in version_info()
def test_includes_commit_line():
    assert "commit:" in version_info()
def test_output_is_multiline():
    assert len(version_info().splitlines()) >= 7
def test_version_info_has_no_empty_lines():
    assert all(line.strip() for line in version_info().splitlines())
def test_version_info_is_repeatable_in_shape():
    assert [x.split(":",1)[0] for x in version_info().splitlines()] == [x.split(":",1)[0] for x in version_info().splitlines()]
