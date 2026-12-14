#!/usr/bin/env python3
"""A Suggestion With Batteries.

The alarm clock gets exactly one line to defend itself, and this
program delivers that line to the grader: a single text file,
``entry.txt``, dropped into whatever output directory the runner
points us at. No arguments, no prompts, no second chances -- much
like the 7:00 alarm itself.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# The three timestamps the clock can prove it showed up for.
RING_TIMES = ("7:00", "7:09", "7:18")

# Where the entry lands when the runner does not say otherwise.
DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"
MAX_LINE_LENGTH = 200


def ring_roll_call(times: tuple[str, ...]) -> str:
    """Render the ring times the way a tired clock would list them."""
    head, last = times[:-1], times[-1]
    return ", ".join(head) + f" and {last}"


def build_excuse() -> str:
    """Assemble the clock's defence from its grievances, in order.

    The joke turns on a demotion: the device was hired as an alarm
    but shipped with a button whose entire purpose is cancelling
    the alarm, so the most honest job title left is a suggestion
    that happens to run on batteries.
    """
    opening = f"I screamed at {ring_roll_call(RING_TIMES)}"
    grievance = "you gave me one job and a snooze button that cancels it"
    verdict = "I'm not an alarm, I'm a suggestion with batteries"
    line = f"{opening} \u2014 {grievance}. {verdict}."
    if len(line) > MAX_LINE_LENGTH:
        raise ValueError(f"excuse runs {len(line)} chars, limit is {MAX_LINE_LENGTH}")
    return line


def resolve_output_dir(environ: dict[str, str]) -> Path:
    """Pick the output directory, honouring the runner's override."""
    return Path(environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR)


def write_entry(directory: Path, line: str) -> Path:
    """Create the directory if needed and write the one-line entry."""
    directory.mkdir(parents=True, exist_ok=True)
    destination = directory / ENTRY_FILENAME
    destination.write_text(line + "\n", encoding="utf-8")
    destination.chmod(0o644)
    return destination


def run(environ: dict[str, str] | None = None) -> int:
    """Build the excuse, file it, and report success to the shell."""
    excuse = build_excuse()
    write_entry(resolve_output_dir(os.environ if environ is None else environ), excuse)
    return 0


if __name__ == "__main__":
    sys.exit(run())
