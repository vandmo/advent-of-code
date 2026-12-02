from itertools import pairwise

ORDER = "roygbv"

part1_colors = "r" + open("input.txt").read().strip()
part2_colors = sorted(part1_colors, key=lambda c: "rvbgyo".index(c))


def distance(f, t):
    fi = ORDER.index(f)
    ti = ORDER.index(t)

    if fi == ti:
        return 6
    return (6 - fi + ti) % 6


print("ANSWER PART 1:", sum(distance(f, t) for f, t in pairwise(part1_colors)))
print("ANSWER PART 2:", sum(distance(f, t) for f, t in pairwise(part2_colors)))
