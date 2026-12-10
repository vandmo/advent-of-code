import heapq

from collections import defaultdict, deque
from typing import Literal

type MazeTile = Literal["#", ".", "@", "S"]
type Point = tuple[int, int]


class Maze:
    grid: dict[Point, MazeTile]
    robots: tuple[Point, ...]
    shelters: tuple[Point, ...]
    width: int
    height: int

    def __init__(self, lines):
        self.grid = defaultdict(lambda: "#")
        robots = set()
        shelters = set()

        for y, line in enumerate(lines):
            for x, c in enumerate(line):
                if c == "@":
                    c = "."
                    robots.add((x, y))
                elif c == "S":
                    shelters.add((x, y))
                self.grid[x, y] = c
        self.width = max(x for x, _ in self.grid.keys()) + 1
        self.height = max(y for _, y in self.grid.keys()) + 1
        self.robots = tuple(sorted(robots))
        self.shelters = tuple(sorted(shelters))


def solve_maze(maze: Maze):
    distance_to_shelter: dict[Point, int] = {}

    def find_distances(shelter: Point) -> dict[Point, int]:
        distances: dict[Point, int] = {}
        visited = set()
        q = deque()
        q.append((0, shelter))
        while q:
            distance, location = q.popleft()
            c = maze.grid[location]
            if location in visited:
                continue
            if c != "#":
                assert location not in distance_to_shelter
                distance_to_shelter[location] = distance
                x, y = location
                for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                    q.append((distance + 1, (x + dx, y + dy)))
            visited.add(location)
        return distances

    # Find distances to all shelters
    for shelter in maze.shelters:
        find_distances(shelter)

    def part1():
        s = 0
        for robot in maze.robots:
            s += distance_to_shelter[robot]
        return s

    def part2():
        visited = set()
        q = [(0, 0, maze.robots)]
        while q:
            _, distance, locations = heapq.heappop(q)
            if locations == maze.shelters:
                return distance
            if locations in visited:
                continue
            for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                new_locations = []
                for location in locations:
                    new_location = (location[0] + dx, location[1] + dy)
                    if maze.grid[new_location] == "#":
                        new_location = location
                    new_locations.append(new_location)
                longest_distance_to_shelter = max(
                    distance_to_shelter[location] for location in new_locations
                )
                new_distance = distance + 1
                heuristics_and_distance = longest_distance_to_shelter + new_distance
                heapq.heappush(
                    q, (heuristics_and_distance, new_distance, tuple(new_locations))
                )
            visited.add(locations)
        assert 0

    return part1(), part2()


def parse_input():
    mazes = []
    current_maze_lines = []
    for line in open("input.txt"):
        line = line.strip()
        if not line:
            assert current_maze_lines
            mazes.append(Maze(current_maze_lines))
            current_maze_lines = []
        current_maze_lines.append(line)
    assert current_maze_lines
    mazes.append(Maze(current_maze_lines))
    return mazes


part1 = 1
part2 = 1
for maze in parse_input():
    maze_part1, maze_part2 = solve_maze(maze)
    part1 *= maze_part1
    part2 *= maze_part2

print("ANSWER PART 1:", part1)
print("ANSWER PART 2:", part2)
