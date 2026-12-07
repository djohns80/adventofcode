import os

import z3


def solve_for(wanted, instructions, locations):
    """Turns every instruction into equations and lets z3 work out where the location is"""
    xs, ys = {}, {}

    def coordinates_of(location):
        if location not in xs:
            xs[location] = z3.Real(f"{location}_x")
            ys[location] = z3.Real(f"{location}_y")
        return xs[location], ys[location]

    solver = z3.Solver()
    for known, (x, y) in locations.items():
        kx, ky = coordinates_of(known)
        solver.add(kx == x, ky == y)
    for instruction in instructions:
        match instruction:
            case ("between", name, a, b):
                nx, ny = coordinates_of(name)
                ax, ay = coordinates_of(a)
                bx, by = coordinates_of(b)
                solver.add(2 * nx == ax + bx, 2 * ny == ay + by)
            case ("offset", name, a, dx, dy):
                nx, ny = coordinates_of(name)
                ax, ay = coordinates_of(a)
                solver.add(nx == ax + dx, ny == ay + dy)
    solver.check()
    model = solver.model()
    x, y = coordinates_of(wanted)
    return int(model[x].as_fraction()), int(model[y].as_fraction())


def main():
    with open(
        os.path.join(os.path.dirname(os.path.realpath(__file__)), "input"),
        "r",
        encoding="utf-8",
    ) as file:
        content = file.read()
    instructions = []
    locations = {}
    for line in content.splitlines():
        match line.split():
            case [name, "is", "between", a, "and", b]:
                instructions.append(("between", name, a, b))
            case [name, "is", vector, "from", a]:
                dx, dy = vector.split(",")
                instructions.append(("offset", name, a, int(dx), int(dy)))
            case [name, "is", "at", position]:
                x, y = position.split(",")
                locations[name] = (int(x), int(y))

    ##########
    # part 1 #
    ##########
    x, y = solve_for("SHOVEL", instructions, locations)
    print("part 1:", f"{x},{y}")

    ##########
    # part 2 #
    ##########
    x, y = solve_for("X", instructions, locations)
    print("part 2:", f"{x},{y}")


if __name__ == "__main__":
    main()
