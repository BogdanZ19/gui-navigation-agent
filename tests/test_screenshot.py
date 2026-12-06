import pytest

from gui_agent.platform.windows import screenshot
from gui_agent.schemas.models import Rect, WindowInfo

WINDOW = WindowInfo(
    handle=1,
    title="Notepad",
    process_id=1,
    class_name="Notepad",
    rect=Rect(0, 0, 40, 30),
    is_foreground=True,
)


def set_window_state(monkeypatch, foreground: int, minimized: bool) -> None:
    monkeypatch.setattr("win32gui.GetForegroundWindow", lambda: foreground)
    monkeypatch.setattr("win32gui.IsIconic", lambda handle: minimized)


@pytest.mark.parametrize("foreground, minimized", [(2, False), (1, True)])
def test_refuses_window_that_is_not_visible_in_front(
    monkeypatch, tmp_path, foreground, minimized
):
    set_window_state(monkeypatch, foreground, minimized)
    output = tmp_path / "window.png"

    with pytest.raises(RuntimeError, match="Notepad"):
        screenshot.capture_window(WINDOW, output)

    assert not output.exists()


def test_captures_window_in_front(monkeypatch, tmp_path):
    set_window_state(monkeypatch, foreground=1, minimized=False)

    output = screenshot.capture_window(WINDOW, tmp_path / "window.png")

    png = output.read_bytes()
    width, height = int.from_bytes(png[16:20]), int.from_bytes(png[20:24])
    assert (width, height) == (40, 30)
