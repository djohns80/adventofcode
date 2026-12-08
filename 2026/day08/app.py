import os
from math import isqrt


def letter_at(seed, position):
    """Works backwards from position to determine where in the seed the letter came from"""
    seed_length = len(seed)
    while position > seed_length:
        extra = position - seed_length
        step = (isqrt(8 * extra + 1) - 1) // 2
        if step * (step + 1) // 2 < extra:
            step += 1
        step_start = seed_length + (step - 1) * step // 2 + 1
        offset = position - step_start
        position = 2 * step - 1 - offset
    return seed[position - 1]


def main():
    with open(
        os.path.join(os.path.dirname(os.path.realpath(__file__)), "input"),
        "r",
        encoding="utf-8",
    ) as file:
        content = file.read()
    lines = content.splitlines()
    seed = lines[0].split(":")[1].strip()
    start = int(lines[1].split(":")[1].strip())
    length = int(lines[2].split(":")[1].strip())

    ##########
    # part 1 #
    ##########
    print("part 1:", "".join(letter_at(seed, start + i) for i in range(length)))

    ##########
    # part 2 #
    ##########
    start += 100000000000000
    print("part 2:", "".join(letter_at(seed, start + i) for i in range(length)))


if __name__ == "__main__":
    main()
