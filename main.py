"""Cash Flow Beats Pure Scarcity.

One line entry calling AI stocks over Bitcoin for the next 12 months.
The reasoning in one breath: AI companies collect cash every quarter
and can compound it, while scarcity alone produces nothing, so Bitcoin
needs a new buyer willing to pay more. Cash flow does the work;
scarcity just waits.
"""

import os
from pathlib import Path

LINE = (
    "AI stocks beat Bitcoin over 12 months: cash flow compounds every "
    "quarter, scarcity just sits there hoping the next buyer pays more."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, "the line must fit the 180 character cap"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
