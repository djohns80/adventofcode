import os

import z3


CONNECTS = {
    "|": {"up", "down"},
    "-": {"left", "right"},
    "F": {"down", "right"},
    "7": {"down", "left"},
    "L": {"up", "right"},
    "J": {"up", "left"},
}
STEPS = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}
OPPOSITE = {"up": "down", "down": "up", "left": "right", "right": "left"}
BASE_TIMES = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def parse_mainboard(lines):
    mainboard = {}
    for row, line in enumerate(lines):
        for col, tile in enumerate(line):
            match tile:
                case "#":
                    continue
                case ".":
                    mainboard[(row, col)] = set(CONNECTS)
                case _:
                    mainboard[(row, col)] = {tile}
    return mainboard


def neighbour_of(position, direction):
    row, col = position
    row_step, col_step = STEPS[direction]
    return row + row_step, col + col_step


def fits(mainboard, position, shape):
    """A shape fits if, on every side, the neighbour could agree about whether they connect"""
    for direction in STEPS:
        connects = direction in CONNECTS[shape]
        neighbour = neighbour_of(position, direction)
        if neighbour not in mainboard:
            if connects:
                return False
            continue
        back = OPPOSITE[direction]
        if not any(
            (back in CONNECTS[other]) == connects for other in mainboard[neighbour]
        ):
            return False
    return True


def eliminate(mainboard):
    """Keeps removing shapes that can't fit until a full pass removes nothing"""
    changed = True
    while changed:
        changed = False
        for position, shapes in mainboard.items():
            still_possible = {
                shape for shape in shapes if fits(mainboard, position, shape)
            }
            if still_possible != shapes:
                mainboard[position] = still_possible
                changed = True


def print_time(shape, position):
    row, col = position
    return BASE_TIMES[shape] * (1 + row + 1000 * col)


def side_pairs(mainboard, position):
    """Each direction from this tile that has a tile next to it, with the pair of positions it would connect"""
    pairs = {}
    for direction in STEPS:
        neighbour = neighbour_of(position, direction)
        if neighbour in mainboard:
            pairs[direction] = (min(position, neighbour), max(position, neighbour))
    return pairs


def tile_rule(shapes, side_connections):
    """The tile must be one of its possible shapes, which fixes each side as connected or not"""
    return z3.Or(
        [
            z3.And(
                [
                    connection == (direction in CONNECTS[shape])
                    for direction, connection in side_connections.items()
                ]
            )
            for shape in shapes
        ]
    )


def separate_loops(mainboard, connected):
    """Groups the tiles into the separate loops formed by the connected pairs"""
    next_to = {position: [] for position in mainboard}
    for a, b in connected:
        next_to[a].append(b)
        next_to[b].append(a)
    loops, visited = [], set()
    for start in mainboard:
        if start in visited:
            continue
        loop, to_visit = set(), [start]
        while to_visit:
            position = to_visit.pop()
            if position not in loop:
                loop.add(position)
                to_visit.extend(next_to[position])
        visited |= loop
        loops.append(loop)
    return loops


def repair(mainboard):
    """Uses z3 to pick a shape for every tile so that all the traces form one loop"""
    sides = {position: side_pairs(mainboard, position) for position in mainboard}
    connections = {
        pair: z3.Bool(str(pair)) for pairs in sides.values() for pair in pairs.values()
    }
    solver = z3.Solver()
    for position, shapes in mainboard.items():
        side_connections = {
            direction: connections[pair] for direction, pair in sides[position].items()
        }
        solver.add(tile_rule(shapes, side_connections))
    while True:
        if solver.check() != z3.sat:
            raise ValueError("the mainboard can't be repaired into a single loop")
        model = solver.model()
        connected = {
            pair
            for pair, connection in connections.items()
            if z3.is_true(model.eval(connection, model_completion=True))
        }
        loops = separate_loops(mainboard, connected)
        if len(loops) == 1:
            break
        for loop in loops:
            crossing = [
                connection
                for (a, b), connection in connections.items()
                if (a in loop) != (b in loop)
            ]
            solver.add(z3.PbGe([(connection, 1) for connection in crossing], 2))
    repaired = {}
    for position, pairs in sides.items():
        directions = {
            direction for direction, pair in pairs.items() if pair in connected
        }
        repaired[position] = next(
            shape for shape, connects in CONNECTS.items() if connects == directions
        )
    return repaired


def main():
    with open(
        os.path.join(os.path.dirname(os.path.realpath(__file__)), "input"),
        "r",
        encoding="utf-8",
    ) as file:
        content = file.read()
    mainboard = parse_mainboard(content.splitlines())
    eliminate(mainboard)

    ##########
    # part 1 #
    ##########
    print(
        "part 1:",
        sum(
            print_time(next(iter(shapes)), position)
            for position, shapes in mainboard.items()
            if len(shapes) == 1
        ),
    )

    ##########
    # part 2 #
    ##########
    repaired = repair(mainboard)
    print(
        "part 2:",
        sum(print_time(shape, position) for position, shape in repaired.items()),
    )


if __name__ == "__main__":
    main()
