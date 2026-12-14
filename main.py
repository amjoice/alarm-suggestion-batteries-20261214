"""Write the alarm clock's one-line excuse to the output folder."""

import os
from pathlib import Path

EXCUSE = (
    "I screamed at 7:00, 7:09, and 7:18, but you gave me one job and a "
    "snooze button that cancels it \u2014 I'm a suggestion with batteries."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
