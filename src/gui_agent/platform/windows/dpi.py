import ctypes

PER_MONITOR_AWARE = 2
PER_MONITOR_AWARE_V2_CONTEXT = -4

_user32 = ctypes.WinDLL("user32")
_user32.SetProcessDpiAwarenessContext.argtypes = [ctypes.c_void_p]
_user32.SetProcessDpiAwarenessContext.restype = ctypes.c_int
_user32.GetThreadDpiAwarenessContext.argtypes = []
_user32.GetThreadDpiAwarenessContext.restype = ctypes.c_void_p
_user32.GetAwarenessFromDpiAwarenessContext.argtypes = [ctypes.c_void_p]
_user32.GetAwarenessFromDpiAwarenessContext.restype = ctypes.c_int


def enable_dpi_awareness() -> None:
    """Make Windows report real pixels to this process instead of scaled ones.

    Must run before any coordinate is read. mss does this too, but only when the
    first screenshot is taken, so positions read earlier would not match it.
    """
    if _user32.SetProcessDpiAwarenessContext(PER_MONITOR_AWARE_V2_CONTEXT):
        return

    # Windows allows this only once per process, so the call also fails when
    # something else (such as mss) has already set it.
    context = _user32.GetThreadDpiAwarenessContext()
    if _user32.GetAwarenessFromDpiAwarenessContext(context) != PER_MONITOR_AWARE:
        raise RuntimeError("Could not enable DPI awareness; coordinates would be wrong")
