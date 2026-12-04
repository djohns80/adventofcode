import os


def known_colours(s):
    return len(set(s.replace("?", "")))


def fewest_instructions(barcode):
    """Smallest p where every column barcode[k::p] has at most one known colour."""
    for p in range(max(1, known_colours(barcode)), len(barcode) + 1):
        if all(known_colours(barcode[k::p]) <= 1 for k in range(p)):
            return p


def main():
    with open(
        os.path.join(os.path.dirname(os.path.realpath(__file__)), "input"),
        "r",
        encoding="utf-8",
    ) as file:
        content = file.read()
    lines = content.splitlines()

    ##########
    # part 1 #
    ##########
    print("part 1:", sum(fewest_instructions(barcode) for barcode in lines))

    ##########
    # part 2 #
    ##########
    print("part 2:", fewest_instructions("".join(lines)))


if __name__ == "__main__":
    main()
