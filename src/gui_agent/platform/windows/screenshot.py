from pathlib import Path
from gui_agent.schemas.models import WindowInfo
import mss
import mss.tools

def capture_window(window: WindowInfo, output_path: Path) -> Path:
    """Capture the visible rectangle of one validated window."""
    
    monitor = win_to_region(window)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with mss.MSS() as sct:
        image = sct.grab(monitor)
        mss.tools.to_png(image.rgb, image.size, output=output_path)    

    return output_path

        
def win_to_region(window: WindowInfo) -> dict[str, int]:
    return {
        "left": window.rect.left,
        "top": window.rect.top,
        "width": window.rect.right - window.rect.left,
        "height": window.rect.bottom - window.rect.top,
    }