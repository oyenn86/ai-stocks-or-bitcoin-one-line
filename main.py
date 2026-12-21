"""AI Stocks or Bitcoin: One Line, One Year Out.

Writes the single committed call to /output/entry.txt.
"""

import os

LINE = (
    "Bitcoin wins the next 12 months: AI stocks must earn back a trillion "
    "dollars of capex, while Bitcoin just needs money to keep getting cheaper."
)

assert len(LINE) <= 180, f"line is {len(LINE)} characters, over the 180 limit"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
