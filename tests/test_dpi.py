import subprocess
import sys


def run_in_new_process(code: str) -> str:
    """DPI awareness is set once per process, so each check needs a fresh one."""
    result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    return result.stdout.strip()


def test_window_manager_import_makes_process_dpi_aware():
    awareness = run_in_new_process("""
import ctypes
import gui_agent.platform.windows.window_manager

value = ctypes.c_int()
ctypes.windll.shcore.GetProcessDpiAwareness(None, ctypes.byref(value))
print(value.value)
""")
    assert awareness == "2"  # 2 = per-monitor aware


def test_coordinates_do_not_change_after_screenshot_library_starts():
    # The taskbar is on the primary monitor. Only fails on a scaled (not 100%) one.
    before, after = run_in_new_process("""
import gui_agent.platform.windows.window_manager
import mss
import win32gui

taskbar = win32gui.FindWindow("Shell_TrayWnd", None)
print(win32gui.GetWindowRect(taskbar))
with mss.MSS():
    print(win32gui.GetWindowRect(taskbar))
""").splitlines()
    assert before == after


def test_works_when_already_dpi_aware():
    run_in_new_process("""
import mss
mss.MSS().close()
import gui_agent.platform.windows.window_manager
""")


def test_raises_when_process_is_locked_to_scaled_coordinates():
    error = run_in_new_process("""
import ctypes
ctypes.windll.shcore.SetProcessDpiAwareness(0)
try:
    import gui_agent.platform.windows.window_manager
except RuntimeError as e:
    print(e)
""")
    assert "DPI" in error
