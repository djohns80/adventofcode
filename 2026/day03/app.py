import os
from itertools import combinations


def main():
    with open(
        os.path.join(os.path.dirname(os.path.realpath(__file__)), "input"),
        "r",
        encoding="utf-8",
    ) as file:
        content = file.read()
    lines = content.splitlines()
    rows = [[c for c, ch in enumerate(line) if ch == "#"] for line in lines]
    trees = {(r, c) for r, cols in enumerate(rows) for c in cols}

    ##########
    # part 1 #
    ##########
    squares_1 = 0
    for row, cols in enumerate(rows):
        for left, right in combinations(cols, 2):
            s = right - left
            if (row + s, left) in trees and (row + s, right) in trees:
                squares_1 += 1
    print("part 1:", squares_1)

    ##########
    # part 2 #
    ##########
    squares_2 = 0
    for (r1, c1), (r2, c2) in combinations(sorted(trees), 2):
        dr = r2 - r1
        dc = c2 - c1
        if dc <= 0:  # only keep sides that are horizontal or down and to the right
            continue
        if (r1 + dc, c1 - dr) in trees and (r2 + dc, c2 - dr) in trees:
            squares_2 += 1
    print("part 2:", squares_2)


if __name__ == "__main__":
    main()
