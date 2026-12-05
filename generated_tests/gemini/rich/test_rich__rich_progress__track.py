import io
import pytest
from rich.progress import track


def test_track_list_disabled():
    items = [1, 2, 3, 4]
    result = list(track(items, description="Testing", disable=True))
    assert result == [1, 2, 3, 4]


def test_track_generator_with_total_and_custom_time():
    t = 0.0

    def fake_time():
        nonlocal t
        t += 0.5
        return t

    gen = (x * 10 for x in range(3))
    result = list(
        track(
            gen,
            description="",
            total=3,
            completed=0,
            auto_refresh=False,
            transient=True,
            get_time=fake_time,
            disable=True,
            show_speed=False,
        )
    )
    assert result == [0, 10, 20]


def test_track_empty_sequence():
    assert list(track([], disable=True)) == []


def test_track_invalid_sequence_raises():
    with pytest.raises(TypeError):
        list(track(123, disable=True))
