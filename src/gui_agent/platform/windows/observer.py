from datetime import datetime
from pathlib import Path

from gui_agent.platform.windows.accessibility import list_elements
from gui_agent.platform.windows.screenshot import capture_window
from gui_agent.platform.windows.window_manager import get_active_window
from gui_agent.schemas.models import Observation


def observe(output_dir: Path) -> Observation:
    """Read the window in front: its info, a screenshot saved in output_dir, and its elements."""
    now = datetime.now().astimezone()
    observation_id = now.strftime("%Y%m%d-%H%M%S-%f") 
    window = get_active_window()
    screenshot = capture_window(window, output_dir / f"{observation_id}.png")
    return Observation(
        id=observation_id,
        window=window,
        screenshot_path=str(screenshot),
        elements=list_elements(window.handle),  
        timestamp=now.isoformat(),
    )
