"""Print the pillow's alibi.

Revision: dropping the stock no-arms plea. A memory-foam pillow
turning witness is a voice only this pillow has, and the three
timestamps are its evidence -- each "five more minutes" lands
five minutes after the last, so the alibi incriminates the owner
while clearing the pillow. Ending on 7:13 keeps the punchline
last. One line, 109 characters, under the 160 gate.
"""

LINE = (
    "I'm memory foam, Your Honor \u2014 I remember everything: "
    "he begged for five more minutes at 7:03, 7:08, and 7:13."
)


def main() -> None:
    print(LINE)
    try:
        from pathlib import Path

        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
