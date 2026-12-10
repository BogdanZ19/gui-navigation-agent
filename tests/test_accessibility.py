import subprocess
import time

import pytest
import win32con
import win32gui

from gui_agent.platform.windows.accessibility import list_elements
from gui_agent.schemas.models import Rect


def notepad_windows() -> list[int]:
    found = []
    win32gui.EnumWindows(
        lambda handle, _: found.append(handle) if win32gui.GetClassName(handle) == "Notepad" else None,
        None,
    )
    return found


def wait_for(check, what: str, timeout: float = 10):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if result := check():
            return result
        time.sleep(0.2)
    pytest.fail(f"Timed out waiting for {what}")


@pytest.fixture
def notepad():
    if notepad_windows():
        pytest.skip("Notepad is already open; close it so the test does not touch your window")
    subprocess.Popen("notepad.exe")
    handle = wait_for(notepad_windows, "Notepad to open")[0]
    yield handle
    win32gui.PostMessage(handle, win32con.WM_CLOSE, 0, 0)


def inside(inner: Rect, outer: Rect) -> bool:
    return (
        outer.left <= inner.left and inner.right <= outer.right
        and outer.top <= inner.top and inner.bottom <= outer.bottom
    )


def test_lists_notepad_text_area_and_menus_inside_its_window(notepad):
    # The window shows up before its content does.
    def text_area_loaded():
        elements = list_elements(notepad)
        return elements if any(e.control_type == "Document" for e in elements) else None

    elements = wait_for(text_area_loaded, "Notepad's text area")
    window = Rect(*win32gui.GetWindowRect(notepad))
    text_area = next(e for e in elements if e.control_type == "Document")
    menus = [e for e in elements if e.control_type == "MenuItem"]

    # Names depend on the display language, so check kinds and positions only.
    assert "Text" in text_area.patterns
    assert inside(text_area.rect, window)
    assert len(menus) >= 3
    for menu in menus:
        assert "ExpandCollapse" in menu.patterns
        assert inside(menu.rect, window)
        assert menu.rect.bottom <= text_area.rect.top
