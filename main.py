"""Write the one-line entry naming Santa's backup reindeer.

The output directory comes from MAKEFUN_OUTPUT_DIR when set, otherwise
/output when writable, otherwise ./output. Standard library only and
fully deterministic.
"""

import os
from pathlib import Path

ENTRY = "Chekhov, Santa's backup reindeer: if he appears in act one, Rudolph won't make it to Christmas Eve."


def output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    default = Path("/output")
    try:
        default.mkdir(parents=True, exist_ok=True)
        if os.access(default, os.W_OK):
            return default
    except OSError:
        pass
    return Path("output")


def main():
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
