"""A fern hands in its resignation.

The fern is done: watered with leftover coffee, praised for surviving it,
and blamed for fainting. Its resignation is one line of at most 199
characters, written to /output/entry.txt for the make.fun
houseplant-review bounty.
"""

import os


class Resignation:
    """One line, built from the fern's three complaints."""

    LIMIT = 199

    def __init__(self) -> None:
        self.verdict = "I quit."
        self.offence = (
            "You watered me with leftover coffee, called it 'a treat', "
            "then wondered why I fainted"
        )
        self.identity = "I am a fern, not a science experiment"
        self.demand = "find yourself another oxygen supplier"

    def line(self) -> str:
        return (
            f"{self.verdict} {self.offence}. "
            f"{self.identity} \u2014 {self.demand}."
        )

    def is_valid(self, text: str) -> bool:
        """The gate accepts UTF-8 text of 1 to 199 characters, not blank."""
        stripped = text.strip()
        return bool(stripped) and stripped == text and len(text) <= self.LIMIT

    def word_count(self) -> int:
        """Economy: a resignation should be short enough to read aloud."""
        return len(self.line().split())

    def __str__(self) -> str:
        return self.line()


def main() -> None:
    resignation = Resignation()
    line = resignation.line()
    if not resignation.is_valid(line):
        raise SystemExit(f"resignation invalid at {len(line)} characters")
    if "  " in line:
        raise SystemExit("resignation has a doubled space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as destination:
        destination.write(line)
    print(
        f"wrote {len(line)}-character, "
        f"{resignation.word_count()}-word resignation to /output/entry.txt"
    )


if __name__ == "__main__":
    main()
