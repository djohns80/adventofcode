import os
from collections import defaultdict


def walk_edge(connections, corner):
    row = [corner, connections[corner][0]]
    while len(connections[row[-1]]) == 3:
        current, previous = row[-1], row[-2]
        row.append(
            next(
                neighbour
                for neighbour in connections[current]
                if neighbour != previous and len(connections[neighbour]) < 4
            )
        )
    return row


def next_row(connections, row, placed):
    return [
        next(neighbour for neighbour in connections[light] if neighbour not in placed)
        for light in row
    ]


def shift(grid_positions, orientation, light, coords):
    x, y = orientation(*grid_positions[light])
    return coords[0] - x, coords[1] - y


def parse_connections(lines):
    connections = defaultdict(list)
    for line in lines:
        light, listed = line.split("-")
        neighbours = listed.split(",")
        connections[light].extend(neighbours)
        for neighbour in neighbours:
            connections[neighbour].append(light)
    return connections


def build_rows(connections):
    corner = next(
        light for light, neighbours in connections.items() if len(neighbours) == 2
    )
    rows = [walk_edge(connections, corner)]
    placed = set(rows[0])
    while len(rows) < len(rows[0]):
        rows.append(next_row(connections, rows[-1], placed))
        placed.update(rows[-1])
    return rows


def main():
    with open(
        os.path.join(os.path.dirname(os.path.realpath(__file__)), "input"),
        "r",
        encoding="utf-8",
    ) as file:
        content = file.read()
    connections = parse_connections(content.splitlines())
    rows = build_rows(connections)

    ##########
    # part 1 #
    ##########
    middle = len(rows) // 2
    print("part 1:", rows[middle][middle])

    ##########
    # part 2 #
    ##########
    grid_positions = {
        light: (x, y) for y, row in enumerate(rows) for x, light in enumerate(row)
    }
    for orientation in [
        lambda x, y: (x, y),
        lambda x, y: (-x, y),
        lambda x, y: (x, -y),
        lambda x, y: (-x, -y),
        lambda x, y: (y, x),
        lambda x, y: (-y, x),
        lambda x, y: (y, -x),
        lambda x, y: (-y, -x),
    ]:
        shifts = {
            shift(grid_positions, orientation, light, coords)
            for light, coords in {
                # "1": (11, 20),  # sample
                # "2": (10, 22),  # sample
                # "3": (12, 20),  # sample
                "1": (47, 30),  # input
                "2": (29, 59),  # input
                "3": (56, 35),  # input
            }.items()
        }
        if len(shifts) == 1:
            dx, dy = shifts.pop()
            x, y = orientation(
                *grid_positions[
                    # "7"  # sample
                    "2026"  # input
                ]
            )
            print("part 2:", f"{x + dx},{y + dy}")
            break


if __name__ == "__main__":
    main()
