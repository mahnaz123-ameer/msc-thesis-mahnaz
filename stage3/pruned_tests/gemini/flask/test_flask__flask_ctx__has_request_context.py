from flask import Flask
from flask.ctx import has_request_context


def test_has_request_context_no_context():
    """Test when no app or request context is active."""
    assert not has_request_context()


def test_has_request_context_with_app_context_only():
    """Test when an application context is active, but no request context."""
    app = Flask(__name__)
    with app.app_context():
        assert not has_request_context()


def test_has_request_context_with_request_context():
    """Test when both an app context and a request context are active."""
    app = Flask(__name__)
    with app.test_request_context():
        assert has_request_context()


def test_has_request_context_nested_contexts():
    """Test nested contexts to ensure proper behavior when entering/exiting."""
    app = Flask(__name__)
    assert not has_request_context()

    with app.app_context():
        assert not has_request_context()

        with app.test_request_context():
            assert has_request_context()

        # Exited request context, back to app context only
        assert not has_request_context()

    assert not has_request_context()
