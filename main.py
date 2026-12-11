"""Phone Dies at 1% entry writer (make.fun).

Competition slug: u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29

One joke about the bargaining at the last percent of battery: at 1%
the phone stops being a tool and starts rationing every action like
a hostage negotiator — one text, chosen wisely — while the charger
sits in the other room.

Running this file writes entry.txt into $MAKEFUN_OUTPUT_DIR when set,
otherwise /output, otherwise the current directory.
"""

import os
from pathlib import Path

ENTRY = (
    "1% battery turns my phone into a hostage negotiator: 'Send one "
    "text. Choose wisely. We both know the charger is in the other "
    "room.'\n"
)


def target_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    directory = target_directory()
    try:
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
