import os
import operator

COMPARISONS = {"<": operator.lt, ">": operator.gt}


def parse_instruction(line):
    instruction, _, condition = line.partition(" if ")
    match instruction.split():
        case ["acc", "=", "acc", "+", number]:
            operation = ("add", int(number))
        case ["acc", "=", number, "-", "acc"]:
            operation = ("subtract", int(number))
    match condition.split():
        case []:
            return operation, None
        case ["acc", ("<" | ">") as comparison, limit]:
            return operation, (comparison, int(limit))


def run_software(instructions, acc):
    for (operation, number), condition in instructions:
        if condition is not None:
            comparision, limit = condition
            if not COMPARISONS[comparision](acc, limit):
                continue
        match operation:
            case "add":
                acc += number
            case "subtract":
                acc = number - acc
    return acc


def undo_operation(operation, number, low, high):
    match operation:
        case "add":
            return low - number, high - number
        case "subtract":
            return number - high, number - low


def split_range(low, high, condition):
    comparison, limit = condition
    match comparison:
        case "<":
            return (low, min(high, limit - 1)), (max(low, limit), high)
        case ">":
            return (max(low, limit + 1), high), (low, min(high, limit))


def merge_range(ranges):
    merged = []
    for low, high in sorted(ranges):
        if low > high:
            continue
        if merged and low <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], high))
        else:
            merged.append((low, high))
    return merged


def reverse_software(instructions, item_number):
    ranges = [(item_number, item_number)]
    for (operation, number), condition in reversed(instructions):
        before = []
        for low, high in ranges:
            undone = undo_operation(operation, number, low, high)
            if condition is None:
                before.append(undone)
            else:
                ran, _ = split_range(*undone, condition)
                _, skipped = split_range(low, high, condition)
                before.extend([ran, skipped])
        ranges = merge_range(before)
    return ranges


def main():
    with open(
        os.path.join(os.path.dirname(os.path.realpath(__file__)), "input"),
        "r",
        encoding="utf-8",
    ) as file:
        content = file.read()
    instructions = [parse_instruction(line) for line in content.splitlines()]

    ##########
    # part 1 #
    ##########
    print("part 1:", run_software(instructions, 2026))

    ##########
    # part 2 #
    ##########
    print(
        "part 2:",
        sum(high - low + 1 for low, high in reverse_software(instructions, 2026)),
    )


if __name__ == "__main__":
    main()
