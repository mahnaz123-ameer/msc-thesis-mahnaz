import pytest
from pydantic._internal._utils import is_valid_identifier




@pytest.mark.parametrize(
    "keyword",
    [
        "def",
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
    ],
)
def test_is_valid_identifier_keywords(keyword: str) -> None:
    assert is_valid_identifier(keyword) is False


