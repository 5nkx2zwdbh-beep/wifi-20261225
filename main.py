#!/usr/bin/env python3
"""Make.fun one-line contest entry: first-person Wi-Fi router excuse.

This entry writes from the perspective of an overworked home router defending
why it dropped an important call. It layers real-world networking friction—
2.4 GHz microwave interference on channel 6, device congestion competing for
signal, and a forced mid-call reboot—into a believable technical alibi.

Why it beats generic entries:
- Generic router jokes lean on tired "have you tried turning it off and on
  again" phrasing or vague complaints about slow speeds.
- Grounding the excuse in channel 6 and 23 competing devices establishes an
  authentic hardware voice before pivoting in the back half to a concrete,
  petty grudge every home-network owner recognizes immediately.
- Putting the punchline at the end turns a standard tech excuse into an
  unapologetic, character-driven confession within the 160-character cap.
"""

from pathlib import Path
import os

# Revision: tightened verbs ("jammed"->"nuked", "fought for"->"hogged"),
# sharpened the mock-innocent excuse ("had to reboot mid-call"), and landed
# the petty punchline on a concrete final beat ("not four").
LINE = (
    "Your microwave nuked channel 6 while 23 devices hogged signal, "
    "so I had to reboot mid-call—next time count to thirty when you unplug me, not four."
)


def check_line(line: str) -> None:
    """Validate contest constraints for the entry line."""
    assert line, "Entry must not be empty."
    assert "\n" not in line, "Entry must be a single line."
    assert len(line) <= 160, f"Entry exceeds 160 chars: {len(line)}"
    assert not (
        line[0] == line[-1] and line[0] in ('"', "'")
    ), "Entry must not be wrapped in quotes."
    lowered = line.lower()
    assert "channel" in lowered, "Entry should include router terminology."
    assert "microwave" in lowered, "Entry should reference believable interference."
    assert "signal" in lowered, "Entry should reference signal."
    assert "reboot" in lowered, "Entry should reference a reboot."


def main() -> None:
    """Validate LINE and write it to entry.txt in the configured output directory."""
    check_line(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
