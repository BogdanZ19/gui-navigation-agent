from PIL import Image

from gui_agent.annotate import PANEL_WIDTH, annotate, element_color, free_spot
from gui_agent.schemas.models import Observation, Rect, UIElement, WindowInfo


def test_draws_each_element_where_it_is_on_the_screenshot(tmp_path):
    screenshot = tmp_path / "shot.png"
    Image.new("RGB", (100, 80), "white").save(screenshot)
    observation = Observation(
        id="x",
        window=WindowInfo(1, "Notes ✓", 1, "Notepad", Rect(1000, 500, 1100, 580), True),
        screenshot_path=str(screenshot),
        # Screen position; on the screenshot it is (40, 20) to (80, 60).
        elements=[UIElement(1, "File", "MenuItem", [], Rect(1040, 520, 1080, 560), ["Invoke"])],
        timestamp="2026-12-11T12:00:00+02:00",
    )

    image = Image.open(annotate(observation, tmp_path / "out.png")).convert("RGB")

    assert image.size == (100 + PANEL_WIDTH, 80)
    assert image.getpixel((79, 50)) == element_color(1)  # right edge of the box
    assert image.getpixel((81, 50)) == (255, 255, 255)  # just outside it


def test_labels_at_the_same_corner_do_not_cover_each_other():
    first = free_spot(0, 0, 20, 13, [], max_x=50)
    second = free_spot(0, 0, 20, 13, [first], max_x=50)
    third = free_spot(0, 0, 20, 13, [first, second], max_x=50)  # no room on the row

    assert second == (21, 0, 41, 13)
    assert third == (0, 14, 20, 27)
