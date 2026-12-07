import pytest

from gui_agent.schemas.models import (
    Action,
    Observation,
    Rect,
    StepResult,
    UIElement,
    WindowInfo,
    from_json,
    to_json,
)

ELEMENT = UIElement(
    id=3,
    name="Save ✓",
    control_type="Button",
    state=["enabled", "focused"],
    rect=Rect(-10, 0, 40, 30),
    patterns=["Invoke"],
)
OBSERVATION = Observation(
    id="run1-0001",
    window=WindowInfo(1, "Notepad", 2, "Notepad", Rect(0, 0, 400, 300), True),
    screenshot_path="screenshots/0001.png",
    elements=[ELEMENT, ELEMENT],
    timestamp="2026-12-07T21:30:00+02:00",
)


@pytest.mark.parametrize(
    "model",
    [
        ELEMENT,
        OBSERVATION,
        Action("click", element_id=3, rationale="Saves the file"),
        Action("type", parameters={"text": "line 1\nline 2"}),
        Action("scroll", x=20, y=15, parameters={"amount": -3}),
        StepResult("run1-0001", "run1-0002", "File was saved", "ok"),
        StepResult("run1-0001", "run1-0001", None, "retry"),
    ],
)
def test_is_unchanged_after_saving_and_loading(model):
    text = to_json(model)

    assert from_json(type(model), text) == model
    assert "\n" not in text  # the run log stores one object per line
