"""Passive-aggressive coffee machine note entry.

130 chars / 130 bytes, cap 180. One mechanism: the note writer has
already outsourced the punishment to named Dana, who has accepted the
culprit's supposed Friday descaling offer with one quoted word.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "To whoever left two drops at 8:47: fresh pot's brewing, and I told "
    "Dana you volunteered to descale it Friday. She said, 'Finally.'"
)

CAP = 180


def check_entry() -> None:
    """Assert the note fits the cap and lands on Dana's verdict."""
    assert len(ENTRY) == 130, len(ENTRY)
    assert len(ENTRY.encode("utf-8")) == 130
    assert len(ENTRY) <= CAP
    assert ENTRY.endswith("She said, 'Finally.'")
    assert "two drops at 8:47" in ENTRY
    assert "\n" not in ENTRY


def write_entry() -> Path:
    """Write the note to entry.txt and entry under the output dir."""
    check_entry()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    for name in ("entry.txt", "entry"):
        path = output_dir / name
        path.write_text(ENTRY + "\n", encoding="utf-8")
        try:
            path.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        except PermissionError:
            pass
    return output_dir


def main() -> None:
    output_dir = write_entry()
    print(ENTRY)
    print(f"wrote {output_dir / 'entry.txt'} ({len(ENTRY)} chars, cap {CAP})")


if __name__ == "__main__":
    main()
