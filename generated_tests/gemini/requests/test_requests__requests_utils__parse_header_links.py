import pytest
from requests.utils import parse_header_links


def test_parse_header_links_multiple():
    header = '<http://example.com/1>; rel="next"; type="text/html", <http://example.com/2>; rel=prev'
    res = parse_header_links(header)
    assert res == [
        {"url": "http://example.com/1", "rel": "next", "type": "text/html"},
        {"url": "http://example.com/2", "rel": "prev"},
    ]


def test_parse_header_links_single_no_params():
    assert parse_header_links("<http://example.com>") == [{"url": "http://example.com"}]


def test_parse_header_links_empty_or_quotes():
    assert parse_header_links("") == []
    assert parse_header_links(" ' \" ") == []


def test_parse_header_links_invalid_type():
    with pytest.raises(AttributeError):
        parse_header_links(None)
