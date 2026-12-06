import io
from pathlib import Path

from gui_agent import cli
from gui_agent.schemas.models import Rect, WindowInfo


def test_prints_and_captures_the_same_window(monkeypatch):
    stdout = io.TextIOWrapper(io.BytesIO(), encoding="cp1252")
    windows = [
        WindowInfo(handle, title, 1, "Notepad", Rect(0, 0, 40, 30), True)
        for handle, title in [(1, "Notes ✓"), (2, "Other")]
    ]
    looked_up = iter(windows)
    captured = []

    def fake_capture(window, path):
        captured.append((window, path))
        return path

    monkeypatch.setattr("sys.argv", ["gui-agent", "test"])
    monkeypatch.setattr("sys.stdout", stdout)
    monkeypatch.setattr("time.sleep", lambda seconds: None)
    monkeypatch.setattr(cli, "get_active_window", lambda: next(looked_up))
    monkeypatch.setattr(cli, "capture_window", fake_capture)

    cli.main()

    stdout.flush()
    printed = stdout.buffer.getvalue().decode("utf-8")
    assert "Notes ✓" in printed
    assert "Other" not in printed
    assert captured == [(windows[0], Path(".artifacts/window.png"))]
