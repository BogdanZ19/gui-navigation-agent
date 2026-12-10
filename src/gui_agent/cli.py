import argparse
import sys
import time
from pathlib import Path
from gui_agent.platform.windows.observer import observe
from gui_agent.schemas.models import to_json

ARTIFACTS = Path(".artifacts")


def main():
    sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(
        prog="gui-agent",
        description="Inspect and interact with Windows GUI applications.",
    )

    parser.add_argument(
        "command",
        choices=("observe",),
        help="observe: wait 3 seconds, then save the active window, its screenshot and its elements to .artifacts.",
    )

    parser.parse_args()

    print("Switch to the window to observe (3 seconds)...", flush=True)
    time.sleep(3)
    observation = observe(ARTIFACTS)
    path = ARTIFACTS / f"{observation.id}.json"
    path.write_text(to_json(observation), encoding="utf-8")
    print(f"{observation.window.title}: {len(observation.elements)} elements")
    print(path)


if __name__ == "__main__":
    main()
