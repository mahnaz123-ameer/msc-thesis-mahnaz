import pytest
from requests.utils import is_valid_cidr


@pytest.mark.parametrize(
    "cidr",
    ["192.168.1.0/24", "10.0.0.1/8", "127.0.0.1/32", "0.0.0.0/1"],
)
def test_is_valid_cidr_true(cidr):
    assert is_valid_cidr(cidr) is True


@pytest.mark.parametrize(
    "cidr",
    [
        "",
        "192.168.1.0",
        "192.168.1.0/24/1",
        "192.168.1.0/0",
        "192.168.1.0/33",
        "192.168.1.0/-1",
        "192.168.1.0/abc",
        "999.999.999.999/24",
        "not_an_ip/24",
    ],
)
def test_is_valid_cidr_false(cidr):
    assert is_valid_cidr(cidr) is False


def test_is_valid_cidr_invalid_type():
    with pytest.raises(AttributeError):
        is_valid_cidr(None)
