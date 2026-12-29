"""Entry for the make.fun bounty "The Song on Repeat in Your Headphones
the Longest".

Writes one line to /output/entry.txt: the song kept on repeat the
longest, plus the concrete moment that kept the replay button busy.
"""

import os

LINE = (
    '"Fourth of July" by Sufjan Stevens \u2014 looped on night walks '
    'all winter after my mom died, for the ending where '
    '"we\'re all gonna die" repeats until it stops scaring me.'
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
