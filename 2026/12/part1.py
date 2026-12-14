from collections import deque
from math import inf

type Point = tuple[int, int]


class Room:
    id: str
    recursive: dict[Point, str]
    mundane: dict[Point, str]

    def __init__(self, id, recursive, mundane):
        self.id = id
        self.recursive = recursive
        self.mundane = mundane


def parse():
    def parse_room(lines):
        id, recursive, mundane = lines.split("\n\n")
        _, id, _ = id.split('"')
        recursive_grid = {}
        mundance_grid = {}
        for y, line in enumerate(recursive.split("\n")):
            for x, c in enumerate(line):
                recursive_grid[x, y] = c
        for y, line in enumerate(mundane.split("\n")):
            for x, c in enumerate(line):
                mundance_grid[x, y] = c
        return Room(id, recursive=recursive_grid, mundane=mundance_grid)

    lines = open("input.txt").read()
    rooms = [parse_room(room) for room in lines.split("\n\n\n")]
    mundane_maxx = max(x for x, _ in rooms[0].mundane.keys())
    mundane_maxy = max(y for _, y in rooms[0].mundane.keys())
    recursive_maxx = max(x for x, _ in rooms[0].recursive.keys())
    recursive_maxy = max(y for _, y in rooms[0].recursive.keys())
    assert mundane_maxx == recursive_maxx and mundane_maxy == recursive_maxy
    return {room.id: room for room in rooms}, mundane_maxx + 1, mundane_maxy + 1


rooms, width, height = parse()


def solve_mundane(grid) -> dict[Point, dict[Point, int]]:
    maxx = max(x for x, _ in grid.keys())
    maxy = max(y for _, y in grid.keys())
    left: Point | None = None
    right: Point | None = None
    upper: Point | None = None
    lower: Point | None = None
    for y in range(maxy + 1):
        if grid[0, y] == ".":
            assert left is None
            left = 0, y
        if grid[maxx, y] == ".":
            assert right is None
            right = maxx, y
    for x in range(maxx + 1):
        if grid[x, 0] == ".":
            assert upper is None
            upper = x, 0
        if grid[x, maxy] == ".":
            assert lower is None
            lower = x, maxy
    assert left is not None
    assert right is not None
    assert upper is not None
    assert lower is not None

    def find_distances(start: Point) -> dict[Point, int]:
        distances: dict[Point, int] = {}
        visited = set()
        q = deque()
        q.append((0, start))
        while q:
            distance, location = q.popleft()
            c = grid.get(location)
            if location in visited:
                continue
            if c == ".":
                assert location not in distances
                distances[location] = distance
                x, y = location
                for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                    q.append((distance + 1, (x + dx, y + dy)))
            visited.add(location)
        return distances

    edges_by_location: dict[Point, dict[Point, int]] = {}

    def add(distance: int | None, s: Point, t: Point):
        if distance is not None:
            edges_by_location.setdefault(s, {})[t] = distance
            edges_by_location.setdefault(t, {})[s] = distance

    upper_distances = find_distances(upper)
    right_distances = find_distances(right)
    lower_distances = find_distances(lower)
    add(upper_distances.get(right), upper, right)
    add(upper_distances.get(lower), upper, lower)
    add(upper_distances.get(left), upper, left)
    add(right_distances.get(lower), right, lower)
    add(right_distances.get(left), right, left)
    add(lower_distances.get(left), lower, left)
    return edges_by_location


def solve_recursive(
    grid: dict[Point, str],
    inner_edges_by_room: dict[str, dict[Point, dict[Point, int]]],
    level: int,
    width: int,
    height: int,
) -> dict[Point, dict[Point, int]]:
    maxx = width - 1
    maxy = height - 1
    inner_maxx = (width**level) - 1
    inner_maxy = (height**level) - 1
    outer_maxx = (width ** (level + 1)) - 1
    outer_maxy = (height ** (level + 1)) - 1

    def find_distances(start: tuple[Point, Point]):
        visited = set()
        distances: dict[tuple[Point, Point], int] = {}
        q: deque[tuple[int, tuple[Point, Point]]] = deque()
        q.append((0, start))
        while q:
            distance, entry = q.popleft()
            if entry in visited:
                continue
            outer_location, inner_location = entry
            if outer_location not in grid:
                continue
            distances[entry] = distance
            outer_x, outer_y = outer_location
            inner_x, inner_y = inner_location
            room = inner_edges_by_room[grid[outer_location]]
            for inner_target in room.get(inner_location, {}).items():
                target_inner_location, inner_distance = inner_target
                q.append(
                    (distance + inner_distance, (outer_location, target_inner_location))
                )

            if inner_y == 0:  # upper
                q.append(
                    (distance + 1, ((outer_x, outer_y - 1), (inner_x, inner_maxy)))
                )
            elif inner_y == inner_maxy:  # lower
                q.append((distance + 1, ((outer_x, outer_y + 1), (inner_x, 0))))
            elif inner_x == 0:  # left
                q.append(
                    (distance + 1, ((outer_x - 1, outer_y), (inner_maxx, inner_y)))
                )
            elif inner_x == inner_maxx:  # right
                q.append((distance + 1, ((outer_x + 1, outer_y), (0, inner_y))))
            visited.add(entry)
        return distances

    # Collect all entry points on the outer edge. Represented as (<outer grid location>, <location in inner grid>)
    entries: set[tuple[Point, Point]] = set()
    for x in range(width):
        room_upper = inner_edges_by_room[grid[x, 0]]
        for entry in [entry[0] for entry in room_upper.items() if entry[0][1] == 0]:
            entries.add(((x, 0), entry))
        room_lower = inner_edges_by_room[grid[x, maxy]]
        for entry in [
            entry[0] for entry in room_lower.items() if entry[0][1] == inner_maxy
        ]:
            entries.add(((x, maxy), entry))
    for y in range(height):
        room_left = inner_edges_by_room[grid[0, y]]
        for entry in [entry[0] for entry in room_left.items() if entry[0][0] == 0]:
            entries.add(((0, y), entry))
        room_right = inner_edges_by_room[grid[maxx, y]]
        for entry in [
            entry[0] for entry in room_right.items() if entry[0][0] == inner_maxx
        ]:
            entries.add(((maxx, y), entry))
    distances: dict[Point, dict[Point, int]] = {}

    def expand(outer: Point, inner: Point) -> Point:
        outer_x, outer_y = outer
        inner_x, inner_y = inner
        return (outer_x * (width**level) + inner_x), (
            outer_y * (height**level) + inner_y
        )

    for entry in entries:
        for found_entry, distance in find_distances(entry).items():
            if entry == found_entry:
                continue
            source = expand(*entry)
            target = expand(*found_entry)

            def on_outer_edge(p):
                x, y = p
                return x == 0 or x == outer_maxx or y == 0 or y == outer_maxy

            if on_outer_edge(source) and on_outer_edge(target):
                distances.setdefault(source, {})[target] = distance
    return distances


edges_by_room: dict[str, dict[Point, dict[Point, int]]] = {
    room.id: solve_mundane(room.mundane) for room in rooms.values()
}

for level in range(1 + 8):  # initial + 8 more recursions
    new_edges_by_room = {}
    for roomid in rooms.keys():
        room = rooms[roomid]
        new_edges_by_room[roomid] = solve_recursive(
            room.recursive, edges_by_room, level + 1, width, height
        )
    edges_by_room = new_edges_by_room

maxx = width**10 - 1

answer = inf
for (source_x, _), targets in edges_by_room["T"].items():
    if source_x != 0:
        continue
    for (target_x, _), distance in targets.items():
        if target_x != maxx:
            continue
        answer = min(answer, distance)

print("ANSWER PART 1:", answer)
