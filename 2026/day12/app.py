import heapq
import os

STEPS = {"N": (-1, 0), "S": (1, 0), "W": (0, -1), "E": (0, 1)}
OPPOSITE = {"N": "S", "S": "N", "W": "E", "E": "W"}


def parse_room(block):
    header, recursive, mundane = block.split("\n\n")
    name = header.split('"')[1]
    return name, (recursive.splitlines(), mundane.splitlines())


def door_positions(size):
    """The only doors that lead anywhere are in the middle of each edge"""
    middle = size // 2
    return {
        "N": (0, middle),
        "S": (size - 1, middle),
        "W": (middle, 0),
        "E": (middle, size - 1),
    }


def neighbours_of(tile):
    row, col = tile
    return [(row + row_step, col + col_step) for row_step, col_step in STEPS.values()]


def distances_from(empty_spaces, start):
    """How many steps it takes to get from the start to every empty space it can reach"""
    distances = {start: 0}
    new_tiles = {start}
    steps = 0
    while new_tiles:
        steps += 1
        new_tiles = {
            neighbour
            for tile in new_tiles
            for neighbour in neighbours_of(tile)
            if neighbour in empty_spaces and neighbour not in distances
        }
        for tile in new_tiles:
            distances[tile] = steps
    return distances


def mundane_door_steps(mundane):
    """Steps between each pair of doors that connect inside the mundane room"""
    empty_spaces = {
        (row, col)
        for row, line in enumerate(mundane)
        for col, tile in enumerate(line)
        if tile == "."
    }
    doors = door_positions(len(mundane))
    room_door_steps = {}
    for from_door, start in doors.items():
        distances = distances_from(empty_spaces, start)
        room_door_steps[from_door] = {
            to_door: distances[end]
            for to_door, end in doors.items()
            if to_door != from_door and end in distances
        }
    return room_door_steps


def moves_from(rooms_grid, door_steps, position, door):
    """Every door you can get to in one move: across this room, or into the room next door"""
    moves = [
        ((position, to_door), steps)
        for to_door, steps in door_steps[rooms_grid[position]][door].items()
    ]
    row, col = position
    row_step, col_step = STEPS[door]
    neighbour = (row + row_step, col + col_step)
    if neighbour in rooms_grid:
        moves.append(((neighbour, OPPOSITE[door]), 1))
    return moves


def fewest_steps_from(rooms_grid, door_steps, start):
    """Always carries on from the closest door reached so far, until every reachable door has been found"""
    fewest = {start: 0}
    queue = [(0, start)]
    while queue:
        steps, (position, door) = heapq.heappop(queue)
        if steps > fewest[(position, door)]:
            continue
        for reached, cost in moves_from(rooms_grid, door_steps, position, door):
            if reached not in fewest or steps + cost < fewest[reached]:
                fewest[reached] = steps + cost
                heapq.heappush(queue, (steps + cost, reached))
    return fewest


def recursive_door_steps(recursive, door_steps):
    """Steps between each pair of doors when every room in the grid is the level below"""
    rooms_grid = {
        (row, col): name
        for row, line in enumerate(recursive)
        for col, name in enumerate(line)
    }
    doors = door_positions(len(recursive))
    room_door_steps = {}
    for from_door, start in doors.items():
        fewest = fewest_steps_from(rooms_grid, door_steps, (start, from_door))
        room_door_steps[from_door] = {
            to_door: fewest[(end, to_door)]
            for to_door, end in doors.items()
            if to_door != from_door and (end, to_door) in fewest
        }
    return room_door_steps


def main():
    with open(
        os.path.join(os.path.dirname(os.path.realpath(__file__)), "input"),
        "r",
        encoding="utf-8",
    ) as file:
        content = file.read()
    rooms = dict(parse_room(block) for block in content.strip().split("\n\n\n"))
    door_steps = {
        name: mundane_door_steps(mundane) for name, (_, mundane) in rooms.items()
    }

    ##########
    # part 1 #
    ##########
    # deploying the workshop is one level, then each of the eight expansions adds another
    for _ in range(1 + 8):
        door_steps = {
            name: recursive_door_steps(recursive, door_steps)
            for name, (recursive, _) in rooms.items()
        }
    print("part 1:", door_steps["T"]["W"]["E"])


if __name__ == "__main__":
    main()
