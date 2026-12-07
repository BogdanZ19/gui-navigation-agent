import json
from dataclasses import asdict, dataclass, field, is_dataclass
from typing import Any, Literal, get_args, get_origin, get_type_hints

@dataclass
class Rect:
    left: int
    top: int
    right: int
    bottom: int

    @property
    def center(self) -> tuple[int, int]:
        return (
            (self.left + self.right) // 2,
            (self.top + self.bottom) // 2,
        )
        
@dataclass
class WindowInfo:
    handle: int
    title: str
    process_id: int
    class_name: str
    rect: Rect
    is_foreground: bool


@dataclass
class UIElement:
    id: int  # unique only within its Observation
    name: str
    control_type: str
    state: list[str]
    rect: Rect
    patterns: list[str]


@dataclass
class Observation:
    id: str
    window: WindowInfo
    screenshot_path: str
    elements: list[UIElement]
    timestamp: str  


@dataclass
class Action:
    type: Literal["click", "double_click", "type", "hotkey", "scroll"]
    element_id: int | None = None
    x: int | None = None
    y: int | None = None
    parameters: dict[str, str | int] = field(default_factory=dict)
    rationale: str = ""


@dataclass
class StepResult:
    before_id: str
    after_id: str
    verified_effect: str | None  # None when no effect could be confirmed
    outcome: Literal["ok", "retry", "replan"]


def to_json(model: Any) -> str:
    return json.dumps(asdict(model))


def from_json[T](model_type: type[T], text: str) -> T:
    return _build(model_type, json.loads(text))


# shortcut: rebuilds dataclasses and lists of them, extend if one is ever optional or in a dict.
def _build(kind: Any, value: Any) -> Any:
    if is_dataclass(kind):
        hints = get_type_hints(kind)
        return kind(**{name: _build(hints[name], v) for name, v in value.items()})
    if get_origin(kind) is list:
        return [_build(get_args(kind)[0], v) for v in value]
    return value
