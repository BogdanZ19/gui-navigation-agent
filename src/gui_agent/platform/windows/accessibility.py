import uiautomation as auto

from gui_agent.schemas.models import Rect, UIElement

# Patterns the agent can act through or read; the many others are noise for the model.
PATTERNS = {
    "Invoke": auto.PatternId.InvokePattern,
    "Toggle": auto.PatternId.TogglePattern,
    "ExpandCollapse": auto.PatternId.ExpandCollapsePattern,
    "SelectionItem": auto.PatternId.SelectionItemPattern,
    "Value": auto.PatternId.ValuePattern,
    "RangeValue": auto.PatternId.RangeValuePattern,
    "Text": auto.PatternId.TextPattern,
    "Scroll": auto.PatternId.ScrollPattern,
}


# shortcut: one call per property, about 3x slower than a UIA cache request (0.4 s on File Explorer);
# switch to a cache request if observing becomes a bottleneck.
def list_elements(handle: int) -> list[UIElement]:
    """List a window's elements in tree order. Rects are in screen pixels, like the window's."""
    focused = auto.GetFocusedControl()
    elements = []
    for control, _depth in auto.WalkControl(auto.ControlFromHandle(handle)):
        if not control.IsControlElement:
            continue  # layout and decoration, like icon glyphs
        rect = control.BoundingRectangle
        if rect.isempty():
            continue  # no area, so nothing to see or click

        patterns = {}
        for name, pattern_id in PATTERNS.items():
            if pattern := control.GetPattern(pattern_id):
                patterns[name] = pattern

        elements.append(UIElement(
            id=len(elements) + 1,
            name=control.Name,
            control_type=control.ControlTypeName.removesuffix("Control"),
            state=get_state(control, patterns, focused),
            rect=Rect(rect.left, rect.top, rect.right, rect.bottom),
            patterns=list(patterns),
        ))
    return elements


def get_state(control: auto.Control, patterns: dict, focused: auto.Control | None) -> list[str]:
    state = []
    if not control.IsEnabled:
        state.append("disabled")
    if control.IsOffscreen:
        state.append("offscreen")
    # Not HasKeyboardFocus: hidden input panes in modern apps report it even when unfocused.
    if focused and auto.ControlsAreSame(control, focused):
        state.append("focused")
    if "Toggle" in patterns and patterns["Toggle"].ToggleState == auto.ToggleState.On:
        state.append("checked")
    if "SelectionItem" in patterns and patterns["SelectionItem"].IsSelected:
        state.append("selected")
    if "ExpandCollapse" in patterns:
        expand = patterns["ExpandCollapse"].ExpandCollapseState
        if expand == auto.ExpandCollapseState.Expanded:
            state.append("expanded")
        elif expand == auto.ExpandCollapseState.Collapsed:
            state.append("collapsed")
    return state
