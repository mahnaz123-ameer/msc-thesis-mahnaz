from unittest.mock import MagicMock, patch
import pytest

from fastapi.telemetry._api import get_telemetry_data


@patch("fastapi.telemetry._api._get_request_telemetry")
def test_get_telemetry_data_with_context_and_data(mock_get_request_telemetry):
    # Arrange
    mock_context = MagicMock()
    mock_telemetry = MagicMock()
    mock_data = {"route": "/items", "method": "GET"}
    mock_telemetry.data = mock_data
    mock_get_request_telemetry.return_value = mock_telemetry

    # Act
    result = get_telemetry_data(mock_context)

    # Assert
    mock_get_request_telemetry.assert_called_once_with(mock_context)
    assert result == mock_data


@patch("fastapi.telemetry._api._get_request_telemetry")
def test_get_telemetry_data_with_default_context(mock_get_request_telemetry):
    # Arrange
    mock_telemetry = MagicMock()
    mock_data = {"trace_id": "12345"}
    mock_telemetry.data = mock_data
    mock_get_request_telemetry.return_value = mock_telemetry

    # Act
    result = get_telemetry_data()

    # Assert
    mock_get_request_telemetry.assert_called_once_with(None)
    assert result == mock_data


@patch("fastapi.telemetry._api._get_request_telemetry")
def test_get_telemetry_data_returns_none_when_no_telemetry(mock_get_request_telemetry):
    # Arrange
    mock_get_request_telemetry.return_value = None

    # Act
    result = get_telemetry_data()

    # Assert
    mock_get_request_telemetry.assert_called_once_with(None)
    assert result is None


@patch("fastapi.telemetry._api._get_request_telemetry")
def test_get_telemetry_data_returns_none_when_telemetry_data_is_none(mock_get_request_telemetry):
    # Arrange
    mock_telemetry = MagicMock()
    mock_telemetry.data = None
    mock_get_request_telemetry.return_value = mock_telemetry

    # Act
    result = get_telemetry_data()

    # Assert
    mock_get_request_telemetry.assert_called_once_with(None)
    assert result is None
