from collections import defaultdict
from itertools import batched
import math

connections = defaultdict(list)
for line in open("input.txt"):
    line = line.strip()
    if not line:
        continue
    source, targets = line.split("-")
    source = int(source)
    targets = [int(t) for t in targets.split(",")]
    for target in targets:
        connections[source].append(target)
        connections[target].append(source)


def layout(connections):
    # Find a corner. A connection with only 2 targets.
    light = next(
        filter(lambda connection: len(connection[1]) == 2, connections.items())
    )[0]
    visited = [light]
    while True:
        candidates = [x for x in connections[light] if x not in visited]
        if not candidates:
            break

        def prio(candidate):
            neighbours_seen = [
                neighbour
                for neighbour in connections[candidate]
                if neighbour in visited
            ]
            neighbours_unseen = [
                neighbour
                for neighbour in connections[candidate]
                if neighbour not in visited
            ]
            return len(neighbours_seen), -len(neighbours_unseen)

        # Choosing the neighbour with most seen neighbours and least unseen neighbours traces the grid in an S-like pattern
        next_light = max(candidates, key=prio)
        visited.append(next_light)
        light = next_light

    return visited


laid_out = layout(connections)
side = math.isqrt(len(laid_out))
assert side**2 == len(laid_out)


even = True
rows = []
for line in batched(laid_out, side):
    if even:
        rows.append(line)
    else:
        rows.append(list(reversed(line)))
    even = not even


TRANSFORMATIONS = (
    ((1, 0), (0, 1)),  # identity
    ((1, 0), (0, -1)),
    ((-1, 0), (0, 1)),
    ((-1, 0), (0, -1)),
    ((0, 1), (1, 0)),
    ((0, 1), (-1, 0)),
    ((0, -1), (1, 0)),
    ((0, -1), (-1, 0)),
)
assert len(set(TRANSFORMATIONS)) == 8

grid = dict()
for y, row in enumerate(rows):
    for x, i in enumerate(row):
        grid[i] = (x, y)


def try_grid(grid):
    dx = 47 - grid[1][0]
    dy = 30 - grid[1][1]
    if grid[2][0] + dx != 29 or grid[2][1] + dy != 59:
        return None
    if grid[3][0] + dx != 56 and grid[3][1] + dy != 35:
        return None
    return grid[2026][0] + dx, grid[2026][1] + dy


def transform(grid, transformation):
    (xtx, xty), (ytx, yty) = transformation
    return {k: (x * xtx + y * xty, x * ytx + y * yty) for k, (x, y) in grid.items()}


def part1():
    return laid_out[(len(laid_out) - 1) // 2]


def part2():
    for transformation in TRANSFORMATIONS:
        transformed = transform(grid, transformation)
        maybe_answer = try_grid(transformed)
        if maybe_answer is not None:
            return ",".join(str(n) for n in maybe_answer)
    assert False


print("ANSWER PART 1:", part1())
print("ANSWER PART2:", part2())
