import pytest

from rich import get_console


@pytest.fixture(autouse=True)
def reset_global_console(monkeypatch):
    """Reset the rich module's cached console before and after each test."""
    import rich

    monkeypatch.setattr(rich, "_console", None)
    yield
    monkeypatch.setattr(rich, "_console", None)


def test_get_console_returns_console_instance():
    console = get_console()
    from rich.console import Console

    assert isinstance(console, Console)


def test_get_console_returns_same_instance_on_repeated_calls():
    first = get_console()
    second = get_console()
    assert first is second


def test_get_console_creates_instance_when_global_is_none():
    import rich

    assert rich._console is None
    console = get_console()
    assert console is not None
    assert rich._console is console


def test_get_console_reuses_existing_global_console():
    import rich
    from rich.console import Console

    existing = Console()
    rich._console = existing
    result = get_console()
    assert result is existing


def test_get_console_does_not_replace_existing_instance():
    import rich
    from rich.console import Console

    existing = Console()
    rich._console = existing
    get_console()
    get_console()
    assert rich._console is existing


def test_get_console_returns_object_with_expected_console_interface():
    console = get_console()
    # A Console instance should expose common console methods.
    assert callable(getattr(console, "print", None))
    assert callable(getattr(console, "log", None))


def test_get_console_rejects_positional_argument():
    with pytest.raises(TypeError):
        get_console("unexpected")  # type: ignore[call-arg]


def test_get_console_rejects_keyword_argument():
    with pytest.raises(TypeError):
        get_console(force=True)  # type: ignore[call-arg]


def test_get_console_rejects_multiple_arguments():
    with pytest.raises(TypeError):
        get_console(1, 2)  # type: ignore[call-arg]


def test_get_console_after_manual_reset_creates_new_instance():
    import rich

    first = get_console()
    rich._console = None
    second = get_console()
    assert second is not first
    assert rich._console is second
