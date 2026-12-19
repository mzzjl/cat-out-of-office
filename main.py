"""Write the cat's out-of-office auto-reply for the make.fun bounty.

One line, in the cat's own voice: the human is away, a suspicious
neighbour controls the food bowl, and the email itself has been
sat on until further notice.
"""

import os

LINE = (
    "Out of office: my human is on vacation, the food bowl is being "
    "managed by a neighbour I do not trust, and your email has been "
    "sat on \u2014 I'll knock it off the desk when I wake up."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
