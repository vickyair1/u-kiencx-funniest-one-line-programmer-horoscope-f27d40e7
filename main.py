"""Funniest One-Line Programmer Horoscope — entry program.

Writes the horoscope line to /output/entry.txt, exactly as judged.
The forecast is built the way a real horoscope is read: the sign,
the promise, and then the clause that turns the promise on its
reader. It stays in forecast voice until the final word.
"""

import os
from pathlib import Path

# The sign and its promise: Aquarius, the sign of systems and
# shared knowledge, is promised a reader at last.
PROMISE = "Aquarius: someone will finally read your documentation this week. "

# The turn: the reader is the author, six months on, meeting their
# own documentation as a stranger would.
TURN = "It will be you, in six months, "

# The final word carries the laugh: recognition arrives as fury.
KICKER = "furious."

HOROSCOPE = PROMISE + TURN + KICKER


def check_gate(text: str) -> None:
    """Fail loudly if the forecast would miss the sealed gate.

    The gate accepts one line of 1 to 159 characters. Plain ASCII
    keeps bytes equal to characters for the smaller-text tie-break,
    and the sign prefix must survive any edit — a horoscope without
    its sign is just a complaint.
    """
    if not 1 <= len(text) <= 159:
        raise ValueError(f"horoscope length {len(text)} outside 1..159")
    if not text.strip() or "\n" in text or "\r" in text:
        raise ValueError("horoscope must be one non-empty line")
    if not text.isascii() or not text.startswith("Aquarius:"):
        raise ValueError("horoscope must be ASCII and name its sign")


def main() -> None:
    check_gate(HOROSCOPE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(HOROSCOPE, encoding="utf-8")
    print(HOROSCOPE, end="")


if __name__ == "__main__":
    main()
