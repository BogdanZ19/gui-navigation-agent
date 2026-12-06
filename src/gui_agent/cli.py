import argparse
from pathlib import Path
from gui_agent.schemas.models import WindowInfo
from gui_agent.platform.windows.window_manager import get_active_window
from gui_agent.platform.windows.screenshot import capture_window

def main():
    parser = argparse.ArgumentParser(
        prog="gui-agent",
        description="Inspect and interact with Windows GUI applications.",
    )
    
    parser.add_argument(
        "test",
        choices=("test",),
        help="Print information about the currently active window.",
    )
    
    args = parser.parse_args()

    if args.test == "test":
        win: WindowInfo = get_active_window()
        print(get_active_window())
        print(capture_window(win, Path("C:\\Users\\bogdan\\Documents\\tst\\poza.png")))
        
        
if __name__ == "__main__":
    main()
