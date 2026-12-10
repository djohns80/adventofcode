import heapq
import os
from math import prod

STEPS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def parse_region(block):
    region = {}
    robots = []
    for row, line in enumerate(block.splitlines()):
        for col, tile in enumerate(line):
            if tile == "#":
                continue
            if tile == "@":
                robots.append((row, col))
            region[(row, col)] = tile
    return region, robots


def neighbours_of(tile):
    row, col = tile
    return [(row + row_step, col + col_step) for row_step, col_step in STEPS]


def fewest_instructions(region, robot):
    """Spreads out from the robot one step at a time until a shelter is reached"""
    all_tiles = {robot}
    new_tiles = {robot}
    steps = 0
    while new_tiles:
        if any(region[tile] == "S" for tile in new_tiles):
            return steps
        new_tiles = {
            neighbour
            for tile in new_tiles
            for neighbour in neighbours_of(tile)
            if neighbour in region
        } - all_tiles
        all_tiles |= new_tiles
        steps += 1


def distances_from(region, start):
    """How many steps it takes to get from the start to every tile it can reach"""
    distances = {start: 0}
    new_tiles = {start}
    steps = 0
    while new_tiles:
        steps += 1
        new_tiles = {
            neighbour
            for tile in new_tiles
            for neighbour in neighbours_of(tile)
            if neighbour in region and neighbour not in distances
        }
        for tile in new_tiles:
            distances[tile] = steps
    return distances


def broadcast(region, robots, step):
    """Every robot that can move in this direction does, the rest stay where they are"""
    row_step, col_step = step
    moved = []
    for row, col in robots:
        neighbour = (row + row_step, col + col_step)
        moved.append(neighbour if neighbour in region else (row, col))
    return tuple(moved)


def fewest_broadcasts(region, robots):
    """Always carries on from the robot positions that look closest to finishing"""
    shelter_distances = []
    for robot in robots:
        shelter = next(
            tile for tile in distances_from(region, robot) if region[tile] == "S"
        )
        shelter_distances.append(distances_from(region, shelter))

    def furthest_to_go(robots):
        return max(
            distances[robot] for distances, robot in zip(shelter_distances, robots)
        )

    start = tuple(robots)
    fewest = {start: 0}
    queue = [(furthest_to_go(start), 0, start)]
    while queue:
        _, instructions, robots = heapq.heappop(queue)
        if all(region[robot] == "S" for robot in robots):
            return instructions
        if instructions > fewest[robots]:
            continue
        for step in STEPS:
            moved = broadcast(region, robots, step)
            if moved not in fewest or instructions + 1 < fewest[moved]:
                fewest[moved] = instructions + 1
                heapq.heappush(
                    queue,
                    (instructions + 1 + furthest_to_go(moved), instructions + 1, moved),
                )


def main():
    with open(
        os.path.join(os.path.dirname(os.path.realpath(__file__)), "input"),
        "r",
        encoding="utf-8",
    ) as file:
        content = file.read()
    regions = [parse_region(block) for block in content.split("\n\n")]

    ##########
    # part 1 #
    ##########
    print(
        "part 1:",
        prod(
            sum(fewest_instructions(region, robot) for robot in robots)
            for region, robots in regions
        ),
    )

    ##########
    # part 2 #
    ##########
    print(
        "part 2:",
        prod(fewest_broadcasts(region, robots) for region, robots in regions),
    )


if __name__ == "__main__":
    main()
