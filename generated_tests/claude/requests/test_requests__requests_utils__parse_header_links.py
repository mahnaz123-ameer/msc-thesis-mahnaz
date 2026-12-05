import pytest
from requests.utils import parse_header_links


def test_single_link():
    assert parse_header_links('<http://example.com/>; rel="next"') == [
        {"url": "http://example.com/", "rel": "next"}
    ]


def test_multiple_links():
    value = '<http://a.com/front.jpeg>; rel=front; type="image/jpeg",<http://a.com/back.jpeg>; rel=back;type="image/jpeg"'
    assert parse_header_links(value) == [
        {"url": "http://a.com/front.jpeg", "rel": "front", "type": "image/jpeg"},
        {"url": "http://a.com/back.jpeg", "rel": "back", "type": "image/jpeg"},
    ]


def test_multiple_links_with_space_separator():
    value = '<http://a.com/1>; rel="prev", <http://a.com/3>; rel="next"'
    result = parse_header_links(value)
    assert [l["url"] for l in result] == ["http://a.com/1", "http://a.com/3"]
    assert [l["rel"] for l in result] == ["prev", "next"]


def test_url_without_params():
    assert parse_header_links("<http://example.com/>") == [{"url": "http://example.com/"}]


def test_empty_string():
    assert parse_header_links("") == []


def test_only_whitespace_and_quotes():
    assert parse_header_links("  '\"  ") == []


def test_single_quoted_params():
    assert parse_header_links("<http://x.com>; rel='next'") == [
        {"url": "http://x.com", "rel": "next"}
    ]


def test_param_without_equals_stops_parsing():
    result = parse_header_links('<http://x.com>; foo; rel="next"')
    assert result == [{"url": "http://x.com"}]


def test_github_style_pagination():
    value = (
        '<https://api.github.com/user/repos?page=3&per_page=100>; rel="next", '
        '<https://api.github.com/user/repos?page=50&per_page=100>; rel="last"'
    )
    result = parse_header_links(value)
    assert len(result) == 2
    assert result[0] == {
        "url": "https://api.github.com/user/repos?page=3&per_page=100",
        "rel": "next",
    }
    assert result[1]["rel"] == "last"


def test_returns_list_of_dicts():
    result = parse_header_links("<http://x.com>; rel=a")
    assert isinstance(result, list)
    assert all(isinstance(l, dict) for l in result)


def test_non_string_raises():
    with pytest.raises(AttributeError):
        parse_header_links(None)
