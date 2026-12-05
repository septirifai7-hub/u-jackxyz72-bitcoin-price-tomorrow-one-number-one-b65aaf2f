"""Bitcoin tomorrow: one number, one reason.

The call is a capitulation bounce: after a double-digit daily flush,
oversold dip-buyers plus short-covering tend to lift the next close.
"""

import os
from pathlib import Path

PRICE = "$44,800"
REASON = (
    "After an 11.4% daily drop into capitulation lows, oversold "
    "dip-buyers and short-covering should lift BTC into tomorrow's close."
)


def compose() -> str:
    return f"{PRICE}. {REASON}"


def main() -> None:
    line = compose()
    assert 1 <= len(line) <= 280 and line.strip()  # gate: 1-280 chars
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
