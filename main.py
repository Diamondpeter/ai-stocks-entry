"""AI Stocks or Bitcoin: One Line, One Year Out.

The call: AI stocks win the next 12 months. Bitcoin's whole thesis is a
fixed supply meeting a richer next buyer. AI stocks own the toll booths --
every prompt, agent and data centre pays them rent, and rent compounds
whether or not anyone feels euphoric about it. Conviction, clarity, one line.
"""

import os

# Final line, sharpened: rent that compounds beats scarcity that waits.
LINE = (
    "AI stocks beat Bitcoin this year: they collect rent on every prompt and "
    "agent on Earth, and rent compounds -- Bitcoin just waits for a richer buyer."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
