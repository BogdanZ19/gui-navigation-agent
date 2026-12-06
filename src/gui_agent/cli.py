import argparse
import sys
import time
from pathlib import Path
from gui_agent.schemas.models import WindowInfo
from gui_agent.platform.windows.window_manager import get_active_window
from gui_agent.platform.windows.screenshot import capture_window

def main():
    sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(
        prog="gui-agent",
        description="Inspect and interact with Windows GUI applications.",
    )
    
    parser.add_argument(
        "test",
        choices=("test",),
        help="Wait 3 seconds, then print and capture the active window.",
    )
    
    args = parser.parse_args()

    if args.test == "test":
        print("Switch to the window to capture (3 seconds)...", flush=True)
        time.sleep(3)
        win: WindowInfo = get_active_window()
        print(win)
        print(capture_window(win, Path(".artifacts/window.png")))
        
        
if __name__ == "__main__":
    main()
