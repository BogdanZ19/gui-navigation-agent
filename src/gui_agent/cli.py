import argparse
import sys
import time
from pathlib import Path
from gui_agent.annotate import annotate
from gui_agent.platform.windows.observer import observe
from gui_agent.schemas.models import Observation, from_json, to_json

ARTIFACTS = Path(".artifacts")


def main():
    sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(
        prog="gui-agent",
        description="Inspect and interact with Windows GUI applications.",
    )

    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser(
        "observe",
        help="wait 3 seconds, then save the active window, its screenshot and its elements to .artifacts",
    )
    annotate_command = commands.add_parser(
        "annotate",
        help="draw a saved observation's elements on its screenshot",
    )
    annotate_command.add_argument("observation", type=Path, help="an observation's .json file")

    args = parser.parse_args()

    if args.command == "observe":
        print("Switch to the window to observe (3 seconds)...", flush=True)
        time.sleep(3)
        observation = observe(ARTIFACTS)
        path = ARTIFACTS / f"{observation.id}.json"
        path.write_text(to_json(observation), encoding="utf-8")
        print(f"{observation.window.title}: {len(observation.elements)} elements")
        print(path)
    else:
        observation = from_json(Observation, args.observation.read_text(encoding="utf-8"))
        print(annotate(observation, args.observation.with_name(f"{args.observation.stem}-annotated.png")))


if __name__ == "__main__":
    main()
