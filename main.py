# The Worst Sentence in a Code Review (make.fun)
# Gate: /output/entry.txt is UTF-8 text of 1 to 280 characters,
# a single line that stands alone: the single worst sentence a
# person could hear in a code review; the judge picks the
# funnier and more specific line.
# Draft basis: maximum specific dread - the refactor target is
# an architecture the company already deprecated, and the news
# never reached your team.

import os

ENTRY = 'Could you refactor this to match the architecture we deprecated last quarter but nobody told your team about yet?'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
