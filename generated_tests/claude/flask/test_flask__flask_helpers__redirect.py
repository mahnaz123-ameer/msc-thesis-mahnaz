import pytest
from flask import Flask, Response as FlaskResponse
from werkzeug.wrappers import Response as WerkzeugResponse

from flask.helpers import redirect


@pytest.fixture
def app():
    app = Flask(__name__)
    app.config["TESTING"] = True
    return app


def test_default_code_is_303_without_app():
    rv = redirect("/target")
    assert rv.status_code == 303


def test_location_header_without_app():
    rv = redirect("/target")
    assert rv.headers["Location"] == "/target"


def test_absolute_url_location():
    rv = redirect("https://example.com/path?q=1")
    assert rv.headers["Location"] == "https://example.com/path?q=1"


@pytest.mark.parametrize("code", [301, 302, 307, 308])
def test_custom_codes(code):
    rv = redirect("/x", code=code)
    assert rv.status_code == code


def test_body_contains_location():
    rv = redirect("/somewhere")
    assert b"/somewhere" in rv.get_data()
    assert rv.mimetype == "text/html"


def test_body_escapes_html():
    rv = redirect('/a"><script>')
    assert b"<script>" not in rv.get_data()


def test_custom_response_class_without_app():
    class MyResponse(WerkzeugResponse):
        pass

    rv = redirect("/x", Response=MyResponse)
    assert isinstance(rv, MyResponse)


def test_default_response_class_without_app():
    rv = redirect("/x")
    assert isinstance(rv, WerkzeugResponse)


def test_inside_app_context_uses_app_response_class(app):
    class AppResponse(FlaskResponse):
        pass

    app.response_class = AppResponse
    with app.app_context():
        rv = redirect("/x")
    assert isinstance(rv, AppResponse)
    assert rv.status_code == 303


def test_inside_app_context_ignores_response_argument(app):
    class Other(WerkzeugResponse):
        pass

    with app.app_context():
        rv = redirect("/x", Response=Other)
    assert not isinstance(rv, Other)
    assert isinstance(rv, app.response_class)


def test_inside_app_context_calls_app_redirect(app, monkeypatch):
    calls = []

    def fake_redirect(location, code=302):
        calls.append((location, code))
        return "sentinel"

    monkeypatch.setattr(app, "redirect", fake_redirect)
    with app.app_context():
        assert redirect("/y", code=301) == "sentinel"
    assert calls == [("/y", 301)]


def test_inside_request_context(app):
    with app.test_request_context("/"):
        rv = redirect("/next", code=302)
    assert rv.status_code == 302
    assert rv.headers["Location"] == "/next"


def test_in_view_function(app):
    @app.route("/old")
    def old():
        return redirect("/new")

    rv = app.test_client().get("/old")
    assert rv.status_code == 303
    assert rv.headers["Location"] == "/new"


def test_empty_location():
    rv = redirect("")
    assert rv.status_code == 303
    assert rv.headers["Location"] == ""


def test_missing_location_raises_type_error():
    with pytest.raises(TypeError):
        redirect()
