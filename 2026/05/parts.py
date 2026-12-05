import sys

from itertools import product

sys.setrecursionlimit(2**30)


def parse(buttons):
    parsed = []
    for button in buttons.split("["):
        button = button.strip().strip("]")
        if not button:
            continue
        parsed.append(button)
    return parsed


def push(digits, button):
    if "->" in button:
        return digits.replace(*button.split("->"))
    elif button.startswith("*"):
        return str(int(digits) * int(button[1:]))
    elif button.startswith("/"):
        return str(int(digits) // int(button[1:]))
    elif button == "oct":
        return oct(int(digits))[2:]
    elif button == "bksp":
        if len(digits) > 1:
            return digits[:-1]
        else:
            return "0"
    else:
        assert button in "0123456789"
        if digits == "0":
            return button
        return digits + button


EXAMPLES = """
1: [9][oct][bksp]
2: [9][/2][/2]
4: [9][/2]
5: [9][oct][/2]
8: [9][*9][bksp]
9: [9]
11: [9][oct]
13: [9][oct][oct]
36: [9][/2][*9]
40: [9][*9][/2]
49: [9][9][/2]
81: [9][*9]
89: [9][*9][1->9]
99: [9][9]
119: [9][oct][9]
121: [9][*9][oct]
143: [9][9][oct]
729: [9][*9][*9]
819: [9][*9][9]
891: [9][9][*9]
999: [9][9][9]
"""

for example in EXAMPLES.split("\n"):
    example = example.strip()
    if not example:
        continue
    expected, buttons = example.split(": ")
    display = "0"
    for button in parse(buttons):
        display = push(display, button)
    assert display == expected

BUTTONS = parse(open("input.txt").read())


def part1():
    reached = set()
    for buttons in product(BUTTONS, repeat=3):
        display = "0"
        for button in buttons:
            display = push(display, button)
        if display in reached:
            continue
        reached.add(display)
    return sum(int(digits) for digits in reached)


def part2():
    reached = set()

    def find_from(display):
        if len(display) > 4:
            return
        if display in reached:
            return
        reached.add(display)
        for button in BUTTONS:
            new_display = push(display, button)
            find_from(new_display)

    find_from("0")
    return sum(int(digits) for digits in reached)


print("ANSWER PART 1:", part1())
print("ANSWER PART 2:", part2())
