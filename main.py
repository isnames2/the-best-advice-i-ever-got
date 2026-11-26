"""Write the entry for 'The Best Advice I Ever Got' (make.fun).

One sentence, 97 characters, about the best advice ever received.
Pure Python standard library only; output is byte-identical on every run.
"""

import os
from pathlib import Path

ENTRY = "My mother said, 'Don't marry a man who is rude to waiters,' and thirty years later I still check."
# Gate: 1-200 characters, one sentence. This entry is 97 characters, one sentence.


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
