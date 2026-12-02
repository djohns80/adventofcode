import os
from collections import Counter


def main():
    with open(
        os.path.join(os.path.dirname(os.path.realpath(__file__)), "input"),
        "r",
        encoding="utf-8",
    ) as file:
        content = file.read()
    program = content.strip()
    waypoints = "roygbv"

    ##########
    # part 1 #
    ##########
    pos = 0
    distance_1 = 0
    for p in program:
        new_pos = waypoints.index(p)
        distance_1 += (new_pos - pos - 1) % len(waypoints) + 1
        pos = new_pos
    print("part 1:", distance_1)

    ##########
    # part 2 #
    ##########
    waypoint_counts = Counter(program)
    pos = 0
    distance_2 = 0
    for wp in "rvbgyo":  # start at r, then go backwards round the loop
        if waypoint_counts[wp]:
            new_pos = waypoints.index(wp)
            distance_2 += (new_pos - pos - 1) % len(waypoints) + 1
            distance_2 += (waypoint_counts[wp] - 1) * len(waypoints)
            pos = new_pos
    print("part 2:", distance_2)


if __name__ == "__main__":
    main()
