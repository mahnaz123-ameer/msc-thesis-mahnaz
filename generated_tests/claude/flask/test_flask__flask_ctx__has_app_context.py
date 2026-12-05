import threading

import pytest
from flask import Flask

from flask.ctx import has_app_context


@pytest.fixture
def app():
    app = Flask(__name__)
    app.config["TESTING"] = True
    return app


def test_false_without_context():
    assert has_app_context() is False


def test_true_inside_app_context(app):
    with app.app_context():
        assert has_app_context() is True


def test_false_after_app_context_exits(app):
    with app.app_context():
        pass
    assert has_app_context() is False


def test_true_inside_request_context(app):
    with app.test_request_context("/"):
        assert has_app_context() is True


def test_true_inside_view_function(app):
    @app.route("/")
    def index():
        return "yes" if has_app_context() else "no"

    with app.test_client() as client:
        assert client.get("/").data == b"yes"


def test_manual_push_and_pop(app):
    ctx = app.app_context()
    ctx.push()
    try:
        assert has_app_context() is True
    finally:
        ctx.pop()
    assert has_app_context() is False


def test_nested_app_contexts(app):
    other = Flask("other")
    with app.app_context():
        with other.app_context():
            assert has_app_context() is True
        assert has_app_context() is True
    assert has_app_context() is False


def test_context_not_shared_with_other_thread(app):
    result = {}

    def worker():
        result["value"] = has_app_context()

    with app.app_context():
        t = threading.Thread(target=worker)
        t.start()
        t.join()
        assert has_app_context() is True
    assert result["value"] is False


def test_false_after_exception_in_context(app):
    with pytest.raises(RuntimeError):
        with app.app_context():
            raise RuntimeError("boom")
    assert has_app_context() is False


def test_returns_bool(app):
    assert isinstance(has_app_context(), bool)
    with app.app_context():
        assert isinstance(has_app_context(), bool)


def test_takes_no_arguments():
    with pytest.raises(TypeError):
        has_app_context(None)
