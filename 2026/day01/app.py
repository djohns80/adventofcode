import os
from collections import Counter
from math import prod


def main():
    with open(
        os.path.join(os.path.dirname(os.path.realpath(__file__)), "input"),
        "r",
        encoding="utf-8",
    ) as file:
        content = file.read()
    lines = content.splitlines()
    counts = Counter(lines).most_common()

    ##########
    # part 1 #
    ##########
    print("part 1:", prod(int(v[0]) for v in counts[:3]))

    ##########
    # part 2 #
    ##########
    print("part 2:", prod(int(v[0]) for v in counts[: -3 - 1 : -1]))


if __name__ == "__main__":
    main()
