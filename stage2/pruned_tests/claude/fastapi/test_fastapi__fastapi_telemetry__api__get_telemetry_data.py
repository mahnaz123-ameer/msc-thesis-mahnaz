from types import SimpleNamespace

import pytest

import fastapi.telemetry._api as telemetry_api
from fastapi.telemetry._api import get_telemetry_data


def test_returns_none_outside_request():
    assert get_telemetry_data() is None


def test_explicit_none_context_outside_request():
    assert get_telemetry_data(None) is None


def test_returns_data_when_request_telemetry_present(monkeypatch):
    payload = {"route": "/items"}
    monkeypatch.setattr(
        telemetry_api, "_get_request_telemetry", lambda context: SimpleNamespace(data=payload)
    )
    assert get_telemetry_data() is payload


def test_returns_none_when_no_request_telemetry(monkeypatch):
    monkeypatch.setattr(telemetry_api, "_get_request_telemetry", lambda context: None)
    assert get_telemetry_data() is None


def test_data_can_be_none(monkeypatch):
    monkeypatch.setattr(
        telemetry_api, "_get_request_telemetry", lambda context: SimpleNamespace(data=None)
    )
    assert get_telemetry_data() is None


def test_context_is_forwarded(monkeypatch):
    received = []
    sentinel_context = object()

    def fake(context):
        received.append(context)
        return None

    monkeypatch.setattr(telemetry_api, "_get_request_telemetry", fake)
    get_telemetry_data(sentinel_context)
    assert received == [sentinel_context]


def test_default_context_forwarded_as_none(monkeypatch):
    received = []

    def fake(context):
        received.append(context)
        return None

    monkeypatch.setattr(telemetry_api, "_get_request_telemetry", fake)
    get_telemetry_data()
    assert received == [None]


def test_empty_otel_context_returns_none():
    otel_context = pytest.importorskip("opentelemetry.context")
    assert get_telemetry_data(otel_context.Context()) is None


def test_current_otel_context_returns_none_outside_request():
    otel_context = pytest.importorskip("opentelemetry.context")
    assert get_telemetry_data(otel_context.get_current()) is None


def test_errors_from_lookup_propagate(monkeypatch):
    def broken(context):
        raise RuntimeError("lookup failed")

    monkeypatch.setattr(telemetry_api, "_get_request_telemetry", broken)
    with pytest.raises(RuntimeError):
        get_telemetry_data()


def test_too_many_arguments_raises():
    with pytest.raises(TypeError):
        get_telemetry_data(None, None)
