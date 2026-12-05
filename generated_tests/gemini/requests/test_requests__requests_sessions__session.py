import warnings
import pytest
from requests.sessions import session, Session


def test_session_returns_session_instance():
    """Test that the session() function returns an instance of Session."""
    s = session()
    assert isinstance(s, Session)


def test_session_deprecation_warning():
    """Test that calling session() raises a DeprecationWarning due to deprecation since version 1.0.0."""
    with pytest.deprecated_call():
        session()


def test_session_multiple_calls_return_distinct_instances():
    """Test that multiple calls to session() return distinct Session objects."""
    s1 = session()
    s2 = session()
    assert s1 is not s2
    assert isinstance(s1, Session)
    assert isinstance(s2, Session)


def test_session_context_manager():
    """Test that the returned session can be used as a context manager."""
    with session() as s:
        assert isinstance(s, Session)
