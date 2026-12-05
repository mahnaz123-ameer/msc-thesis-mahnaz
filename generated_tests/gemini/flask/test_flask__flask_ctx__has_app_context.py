from flask import Flask
from flask.ctx import has_app_context


def test_has_app_context_false_by_default():
    """Test that has_app_context returns False when no app context is active."""
    assert not has_app_context()


def test_has_app_context_true_within_app_context():
    """Test that has_app_context returns True when inside an application context."""
    app = Flask(__name__)
    with app.app_context():
        assert has_app_context()


def test_has_app_context_false_after_context_exits():
    """Test that has_app_context returns False after exiting the application context."""
    app = Flask(__name__)
    with app.app_context():
        assert has_app_context()
    assert not has_app_context()


def test_has_app_context_nested_contexts():
    """Test that has_app_context remains True within nested app contexts."""
    app1 = Flask("app1")
    app2 = Flask("app2")

    with app1.app_context():
        assert has_app_context()
        with app2.app_context():
            assert has_app_context()
        assert has_app_context()

    assert not has_app_context()
