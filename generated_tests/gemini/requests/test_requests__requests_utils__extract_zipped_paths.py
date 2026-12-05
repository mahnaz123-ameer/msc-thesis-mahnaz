import io
import os
from unittest.mock import MagicMock, patch
import zipfile
import pytest

from requests.utils import extract_zipped_paths


def _make_zip_bytes(entries: dict[str, bytes]) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        for name, data in entries.items():
            zf.writestr(name, data)
    return buf.getvalue()


def test_extract_zipped_paths_existing_path_returned_unchanged():
    with patch("requests.utils.os.path.exists", return_value=True):
        assert extract_zipped_paths("/existing/path/file.txt") == "/existing/path/file.txt"


def test_extract_zipped_paths_extracts_member_from_zip_archive():
    zip_bytes = _make_zip_bytes({"pkg/data.pem": b"CERT_CONTENT"})
    written_data: list[bytes] = []

    def fake_exists(p: str) -> bool:
        return p == "/tmp/bundle.zip"

    def fake_write(fd: int, data: bytes) -> int:
        written_data.append(data)
        return len(data)

    with (
        patch("requests.utils.os.path.exists", side_effect=fake_exists),
        patch("requests.utils.zipfile.is_zipfile", return_value=True),
        patch(
            "requests.utils.zipfile.ZipFile",
            side_effect=lambda _p: zipfile.ZipFile(io.BytesIO(zip_bytes), "r"),
        ),
        patch("requests.utils.tempfile.mkstemp", return_value=(99, "/tmp/extracted.pem")) as mkstemp_mock,
        patch("requests.utils.os.write", side_effect=fake_write),
        patch("requests.utils.os.close") as close_mock,
    ):
        result = extract_zipped_paths("/tmp/bundle.zip/pkg/data.pem")

    assert result == "/tmp/extracted.pem"
    assert written_data == [b"CERT_CONTENT"]
    mkstemp_mock.assert_called_once_with(suffix=".pem")
    close_mock.assert_called_once_with(99)


def test_extract_zipped_paths_non_zip_or_missing_member_returns_original_path():
    def fake_exists(p: str) -> bool:
        return p == "/tmp/not_a_zip"

    with (
        patch("requests.utils.os.path.exists", side_effect=fake_exists),
        patch("requests.utils.zipfile.is_zipfile", return_value=False),
    ):
        assert extract_zipped_paths("/tmp/not_a_zip/item.txt") == "/tmp/not_a_zip/item.txt"

    zip_bytes = _make_zip_bytes({"other.txt": b"abc"})

    def fake_exists_zip(p: str) -> bool:
        return p == "/tmp/real.zip"

    with (
        patch("requests.utils.os.path.exists", side_effect=fake_exists_zip),
        patch("requests.utils.zipfile.is_zipfile", return_value=True),
        patch(
            "requests.utils.zipfile.ZipFile",
            side_effect=lambda _p: zipfile.ZipFile(io.BytesIO(zip_bytes), "r"),
        ),
    ):
        assert extract_zipped_paths("/tmp/real.zip/missing.txt") == "/tmp/real.zip/missing.txt"


def test_extract_zipped_paths_empty_string_and_root_split_edge_cases():
    with (
        patch("requests.utils.os.path.exists", return_value=False),
        patch("requests.utils.zipfile.is_zipfile", return_value=False),
    ):
        assert extract_zipped_paths("") == ""
        assert extract_zipped_paths("/no/valid/prefix/file.bin") == "/no/valid/prefix/file.bin"


def test_extract_zipped_paths_closes_fd_even_when_write_fails():
    zip_bytes = _make_zip_bytes({"a.txt": b"hello"})
    close_mock = MagicMock()

    with (
        patch("requests.utils.os.path.exists", side_effect=lambda p: p == "/tmp/a.zip"),
        patch("requests.utils.zipfile.is_zipfile", return_value=True),
        patch(
            "requests.utils.zipfile.ZipFile",
            side_effect=lambda _p: zipfile.ZipFile(io.BytesIO(zip_bytes), "r"),
        ),
        patch("requests.utils.tempfile.mkstemp", return_value=(42, "/tmp/out.txt")),
        patch("requests.utils.os.write", side_effect=OSError("disk full")),
        patch("requests.utils.os.close", close_mock),
    ):
        with pytest.raises(OSError, match="disk full"):
            extract_zipped_paths("/tmp/a.zip/a.txt")

    close_mock.assert_called_once_with(42)


def test_extract_zipped_paths_invalid_inputs_raise_expected_exceptions():
    with pytest.raises(TypeError):
        extract_zipped_paths(None)  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        extract_zipped_paths(12345)  # type: ignore[arg-type]
