"""The keys' one-sentence excuse for locking themselves inside.

Candidates considered:
- panicking because a "quick errand" in pajama pants last time
  meant four hours and a stranger named Dave
- staging a lock-in after being stabbed into the wrong lock
  three times in the dark
- hiding from the takeout menus they were left next to
- resenting the fob for being called "the smart one"

The winner gives the keys a grievance with a history: years in
the chipped bowl by the door, blamed for the fob, and upstaged
by the spare. "Unionized" up front sets the voice, and the
spare key's nickname is the punchline it all builds to.
"""

from pathlib import Path

LINE = (
    "We unionized in the chipped bowl by the door: after years of "
    "taking the blame whenever the fob dies, we're staying in until "
    "you stop calling the spare key 'the responsible one.'"
)
OUTPUT = Path("/output/entry.txt")


def check(line: str) -> str:
    # One sentence, one line, and inside the 200-character gate
    # with room to spare for the trailing newline in the file.
    assert "\n" not in line, "entry must be a single line"
    assert line.endswith(".'"), "entry must be one sentence"
    assert 0 < len(line) + 1 <= 200, "entry is empty or too long"
    return line


def main() -> None:
    check(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"chars={len(LINE)}")


if __name__ == "__main__":
    main()
