import ctypes

PER_MONITOR_AWARE = 2


def enable_dpi_awareness() -> None:
    """Make Windows report real pixels. Must run before any coordinate is read."""
    shcore = ctypes.windll.shcore
    shcore.SetProcessDpiAwareness(PER_MONITOR_AWARE)

    # Windows allows setting this only once per process, so check what is in effect.
    awareness = ctypes.c_int()
    shcore.GetProcessDpiAwareness(None, ctypes.byref(awareness))
    if awareness.value != PER_MONITOR_AWARE:
        raise RuntimeError("Could not enable DPI awareness; coordinates would be wrong")
