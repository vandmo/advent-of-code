from collections import defaultdict

grid = defaultdict(lambda: ".")

for y, line in enumerate(open("input.txt")):
    line = line.strip()
    for x, c in enumerate(line):
        grid[(x, y)] = c

height = max(y for _, y in grid.keys()) + 1
width = max(x for x, _ in grid.keys()) + 1


def square_at(x, y, size, rotation):
    upper_right = x + size - rotation, y + rotation
    lower_right = upper_right[0] - rotation, y + size
    lower_left = x - rotation, lower_right[1] - rotation
    return (
        grid[upper_right] == "#"
        and grid[lower_right] == "#"
        and grid[lower_left] == "#"
    )


def part1():
    answer = 0
    for x in range(width):
        for y in range(height):
            c = grid[(x, y)]
            if c == "#":
                for size in range(1, width):
                    if square_at(x, y, size, 0):
                        answer += 1
    return answer


def part2():
    answer = 0
    for x in range(width):
        for y in range(height):
            c = grid[(x, y)]
            if c == "#":
                for size in range(1, width):
                    for rotation in range(size):
                        if square_at(x, y, size, rotation):
                            answer += 1
    return answer


print("ANSWER PART 1:", part1())
print("ANSWER PART 2:", part2())
