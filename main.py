"""Six, Frozen Bagel, No Witnesses — one line for make.fun."""

import os
from pathlib import Path

LINE = (
    'I burned it because you jammed in a frozen bagel, cranked me to 6, then left to argue with the kettle. I was finishing your sentence, not breakfast.'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

# The line above is the whole entry; the program writes it verbatim.
