import math


def previous_index(i):
    """
    step0 is the step the index lives at. Starting from 0 instead of 1.
    It is the inverse of the formula for 1+2+3+4+5+...
    The first index in that step is then (step0 * (step0 + 1)) // 2 but the formula below is simplified based for the value we want in the end.
    """
    step0 = (math.isqrt(8 * i + 1) - 1) // 2
    return step0 * (step0 + 5) // 2 - i


def find(i, seed):
    while True:
        if i < len(seed):
            return seed[i]
        i = previous_index(i - len(seed))


lines = open("input.txt").readlines()
SEED = lines[0].split(": ")[1].strip()
START = int(lines[1].split(": ")[1])
LENGTH = int(lines[2].split(": ")[1])


def solve(extra_start=0):
    ans = ""
    first = extra_start + START - 1
    for i in range(first, first + LENGTH):
        ans += find(i, SEED)
    return ans


print("ANSWER PART 1:", solve())
print("ANSWER PART 2:", solve(extra_start=100_000_000_000_000))
