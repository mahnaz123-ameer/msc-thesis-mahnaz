from requests.utils import extract_zipped_paths

import os
import tempfile
import zipfile
from pathlib import Path

import pytest


def create_zip_file(directory, name="archive.zip", members=None):
    archive_path = Path(directory) / name
    with zipfile.ZipFile(archive_path, "w") as archive:
        for member, content in (members or {}).items():
            archive.writestr(member, content)
    return str(archive_path)


def test_existing_file_path_is_returned_unchanged(tmp_path):
    file_path = tmp_path / "example.txt"
    file_path.write_text("content")

    result = extract_zipped_paths(str(file_path))

    assert result == str(file_path)


def test_existing_directory_path_is_returned_unchanged(tmp_path):
    directory = tmp_path / "existing"
    directory.mkdir()

    result = extract_zipped_paths(str(directory))

    assert result == str(directory)


def test_nonexistent_regular_path_is_returned_unchanged(tmp_path):
    path = str(tmp_path / "missing.txt")

    assert extract_zipped_paths(path) == path


def test_non_zip_archive_path_is_returned_unchanged(tmp_path):
    archive = tmp_path / "not_a_zip.zip"
    archive.write_text("not a zip file")
    path = str(archive) + "/file.txt"

    assert extract_zipped_paths(path) == path


def test_zip_archive_with_existing_member_extracts_file(tmp_path):
    archive_path = create_zip_file(
        tmp_path,
        members={"file.txt": "hello world"},
    )
    path = os.path.join(archive_path, "file.txt")

    result = extract_zipped_paths(path)

    try:
        assert os.path.isfile(result)
        assert Path(result).read_text() == "hello world"
        assert Path(result).suffix == ".txt"
    finally:
        if os.path.exists(result):
            os.unlink(result)


def test_extracts_member_with_nested_path(tmp_path):
    archive_path = create_zip_file(
        tmp_path,
        members={"folder/subfolder/file.txt": "nested content"},
    )
    path = os.path.join(archive_path, "folder", "subfolder", "file.txt")

    result = extract_zipped_paths(path)

    try:
        assert Path(result).read_text() == "nested content"
        assert Path(result).suffix == ".txt"
    finally:
        if os.path.exists(result):
            os.unlink(result)


def test_missing_member_returns_original_path(tmp_path):
    archive_path = create_zip_file(
        tmp_path,
        members={"existing.txt": "content"},
    )
    path = os.path.join(archive_path, "missing.txt")

    assert extract_zipped_paths(path) == path


def test_extracts_member_without_extension(tmp_path):
    archive_path = create_zip_file(
        tmp_path,
        members={"README": "readme content"},
    )
    path = os.path.join(archive_path, "README")

    result = extract_zipped_paths(path)

    try:
        assert Path(result).read_text() == "readme content"
        assert Path(result).suffix == ""
    finally:
        if os.path.exists(result):
            os.unlink(result)


def test_extracts_member_with_multiple_suffixes(tmp_path):
    archive_path = create_zip_file(
        tmp_path,
        members={"document.tar.gz": "compressed content"},
    )
    path = os.path.join(archive_path, "document.tar.gz")

    result = extract_zipped_paths(path)

    try:
        assert Path(result).read_text() == "compressed content"
        assert Path(result).suffix == ".gz"
    finally:
        if os.path.exists(result):
            os.unlink(result)


def test_extracts_empty_member(tmp_path):
    archive_path = create_zip_file(
        tmp_path,
        members={"empty.txt": ""},
    )
    path = os.path.join(archive_path, "empty.txt")

    result = extract_zipped_paths(path)

    try:
        assert os.path.isfile(result)
        assert Path(result).read_bytes() == b""
    finally:
        if os.path.exists(result):
            os.unlink(result)


def test_extracts_binary_member(tmp_path):
    content = bytes([0, 1, 2, 127, 128, 255])
    archive_path = create_zip_file(
        tmp_path,
        members={"data.bin": content},
    )
    path = os.path.join(archive_path, "data.bin")

    result = extract_zipped_paths(path)

    try:
        assert Path(result).read_bytes() == content
        assert Path(result).suffix == ".bin"
    finally:
        if os.path.exists(result):
            os.unlink(result)


def test_extracts_member_with_unicode_name(tmp_path):
    archive_path = create_zip_file(
        tmp_path,
        members={"資料.txt": "unicode content"},
    )
    path = os.path.join(archive_path, "資料.txt")

    result = extract_zipped_paths(path)

    try:
        assert Path(result).read_text() == "unicode content"
    finally:
        if os.path.exists(result):
            os.unlink(result)


def test_extracts_member_with_spaces_in_name(tmp_path):
    archive_path = create_zip_file(
        tmp_path,
        members={"my file.txt": "space content"},
    )
    path = os.path.join(archive_path, "my file.txt")

    result = extract_zipped_paths(path)

    try:
        assert Path(result).read_text() == "space content"
    finally:
        if os.path.exists(result):
            os.unlink(result)


def test_uses_first_existing_archive_in_path(tmp_path):
    archive_path = create_zip_file(
        tmp_path,
        members={"folder/file.txt": "correct content"},
    )
    path = os.path.join(archive_path, "folder", "file.txt")

    result = extract_zipped_paths(path)

    try:
        assert Path(result).read_text() == "correct content"
    finally:
        if os.path.exists(result):
            os.unlink(result)


def test_returns_original_path_when_archive_member_is_not_found(tmp_path):
    archive_path = create_zip_file(tmp_path, members={"other.txt": "content"})
    path = os.path.join(archive_path, "folder", "missing.txt")

    assert extract_zipped_paths(path) == path


def test_returns_original_path_when_archive_is_empty(tmp_path):
    archive_path = create_zip_file(tmp_path)
    path = os.path.join(archive_path, "missing.txt")

    assert extract_zipped_paths(path) == path


def test_extracts_member_from_archive_with_multiple_members(tmp_path):
    archive_path = create_zip_file(
        tmp_path,
        members={
            "first.txt": "first",
            "second.txt": "second",
            "third.txt": "third",
        },
    )
    path = os.path.join(archive_path, "second.txt")

    result = extract_zipped_paths(path)

    try:
        assert Path(result).read_text() == "second"
    finally:
        if os.path.exists(result):
            os.unlink(result)


def test_extracted_paths_are_distinct_for_repeated_calls(tmp_path):
    archive_path = create_zip_file(
        tmp_path,
        members={"file.txt": "content"},
    )
    path = os.path.join(archive_path, "file.txt")

    first = extract_zipped_paths(path)
    second = extract_zipped_paths(path)

    try:
        assert first != second
        assert Path(first).read_text() == "content"
        assert Path(second).read_text() == "content"
    finally:
        for extracted in (first, second):
            if os.path.exists(extracted):
                os.unlink(extracted)


def test_path_with_existing_parent_but_not_zip_returns_unchanged(tmp_path):
    directory = tmp_path / "ordinary"
    directory.mkdir()
    path = str(directory / "missing.txt")

    assert extract_zipped_paths(path) == path


def test_path_with_nonexistent_parent_returns_unchanged(tmp_path):
    path = str(tmp_path / "missing" / "nested" / "file.txt")

    assert extract_zipped_paths(path) == path


@pytest.mark.parametrize("path", ["", ".", ".."])
def test_edge_case_path_strings_are_returned_or_handled(path):
    result = extract_zipped_paths(path)

    assert isinstance(result, str)


def test_invalid_non_string_path_raises_type_error():
    with pytest.raises(TypeError):
        extract_zipped_paths(None)


def test_invalid_integer_path_raises_type_error():
    with pytest.raises(TypeError):
        extract_zipped_paths(123)


def test_invalid_pathlike_object_raises_type_error(tmp_path):
    path = tmp_path / "missing.txt"

    with pytest.raises(TypeError):
        extract_zipped_paths(path)
