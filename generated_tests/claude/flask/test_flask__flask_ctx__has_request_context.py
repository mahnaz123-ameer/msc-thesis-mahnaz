import threading

import pytest
from flask import Flask

from flask.ctx import has_request_context


@pytest.fixture
def app():
    app = Flask(__name__)
    app.config["TESTING"] = True
    return app


def test_false_without_any_context():
    assert has_request_context() is False


def test_false_with_only_app_context(app):
    with app.app_context():
        assert has_request_context() is False


def test_true_inside_test_request_context(app):
    with app.test_request_context("/"):
        assert has_request_context() is True


def test_false_after_request_context_exits(app):
    with app.test_request_context("/"):
        pass
    assert has_request_context() is False


def test_true_inside_view(app):
    @app.route("/check")
    def check():
        return "yes" if has_request_context() else "no"

    client = app.test_client()
    assert client.get("/check").data == b"yes"


def test_true_with_post_request_context(app):
    with app.test_request_context("/submit", method="POST", data={"a": "1"}):
        assert has_request_context() is True


def test_manual_push_pop(app):
    ctx = app.test_request_context("/")
    ctx.push()
    try:
        assert has_request_context() is True
    finally:
        ctx.pop()
    assert has_request_context() is False


def test_nested_request_contexts(app):
    with app.test_request_context("/a"):
        with app.test_request_context("/b"):
            assert has_request_context() is True
        assert has_request_context() is True
    assert has_request_context() is False


def test_not_visible_in_other_thread(app):
    result = {}

    def worker():
        result["value"] = has_request_context()

    with app.test_request_context("/"):
        t = threading.Thread(target=worker)
        t.start()
        t.join()
    assert result["value"] is False


def test_false_after_exception(app):
    with pytest.raises(ValueError):
        with app.test_request_context("/"):
            raise ValueError("boom")
    assert has_request_context() is False


def test_returns_bool(app):
    assert isinstance(has_request_context(), bool)


def test_takes_no_arguments():
    with pytest.raises(TypeError):
        has_request_context("x")
