import io

from gui_agent import cli
from gui_agent.schemas.models import Observation, Rect, UIElement, WindowInfo, from_json

OBSERVATION = Observation(
    id="20261211-120000-000000",
    window=WindowInfo(1, "Notes ✓", 1, "Notepad", Rect(0, 0, 40, 30), True),
    screenshot_path=".artifacts/20261211-120000-000000.png",
    elements=[UIElement(1, "File", "MenuItem", ["collapsed"], Rect(0, 0, 10, 10), ["Invoke"])],
    timestamp="2026-12-11T12:00:00+02:00",
)


def test_observe_saves_the_observation_to_artifacts(monkeypatch, tmp_path):
    # A console that cannot show ✓ must not crash the command.
    stdout = io.TextIOWrapper(io.BytesIO(), encoding="cp1252")
    monkeypatch.chdir(tmp_path)
    (tmp_path / ".artifacts").mkdir()  # the real observe() makes it when saving the screenshot
    monkeypatch.setattr("sys.argv", ["gui-agent", "observe"])
    monkeypatch.setattr("sys.stdout", stdout)
    monkeypatch.setattr("time.sleep", lambda seconds: None)
    monkeypatch.setattr(cli, "observe", lambda output_dir: OBSERVATION)

    cli.main()

    stdout.flush()
    assert "Notes ✓: 1 elements" in stdout.buffer.getvalue().decode("utf-8")
    saved = tmp_path / ".artifacts" / f"{OBSERVATION.id}.json"
    assert from_json(Observation, saved.read_text(encoding="utf-8")) == OBSERVATION
