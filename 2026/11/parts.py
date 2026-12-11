def parse(line):
    def to_operation(lhs, op, rhs):
        if lhs == "acc":
            assert op == "+"
            return (1, int(rhs))
        else:
            assert rhs == "acc"
            assert op == "-"
            return (-1, int(lhs))

    if "<" in line:
        _, _, lhs, op, rhs, _, _, _, upper = line.split()
        return to_operation(lhs, op, rhs), ("<", int(upper))
    elif ">" in line:
        _, _, lhs, op, rhs, _, _, _, lower = line.split()
        return to_operation(lhs, op, rhs), (">", int(lower))
    else:
        _, _, lhs, op, rhs = line.split()
        return to_operation(lhs, op, rhs), None


program = [parse(line) for line in open("input.txt")]


def merge(left, right):
    leftLower, leftUpper = left
    rightLower, rightUpper = right
    assert leftLower <= leftUpper
    assert rightLower <= rightUpper
    if leftUpper + 1 >= rightLower and leftLower - 1 <= rightUpper:
        return min(leftLower, rightLower), max(leftUpper, rightUpper)
    return None


def merge_ranges(ranges):
    ranges = sorted(ranges)  # creates a copy which allows for in-place edits
    performed_merged = False
    for i in range(len(ranges) - 1):
        left = ranges[i]
        right = ranges[i + 1]
        merged = merge(left, right)
        if merged is not None:
            performed_merged = True
            ranges[i] = None
            ranges[i + 1] = merged
    if performed_merged:
        return merge_ranges(filter(lambda range: range is not None, ranges))
    return ranges


def expand(wanted, instruction):
    (factor, term), condition = instruction
    result = []
    for wl, wu in wanted:
        wl, wu = min(wl, wu), max(wl, wu)
        nwl = wl * factor - term * factor
        nwu = wu * factor - term * factor
        nwl, nwu = min(nwl, nwu), max(nwl, nwu)

        # wl, wu is the lower and upper bound of something that should be the output after this instruction
        # nwl, nwu is the values that gives wl, wu when the operation is applied (disregarding the condtional)

        if condition:
            conditional_operator, limit = condition
            if conditional_operator == ">":
                wu = min(wu, limit)
                if wu >= wl:
                    result.append((wl, wu))
                nwl = max(nwl, limit + 1)
                if nwu >= nwl:
                    result.append((nwl, nwu))
            elif conditional_operator == "<":
                wl = max(wl, limit)
                if wu >= wl:
                    result.append((wl, wu))
                nwu = min(nwu, limit - 1)
                if nwu >= nwl:
                    result.append((nwl, nwu))
        else:
            result.append((nwl, nwu))
    return merge_ranges(result)


def part1():
    acc = 2026
    for instr in program:
        (factor, term), condition = instr
        if condition:
            conditional_operator, limit = condition
            if conditional_operator == ">" and acc > limit:
                acc = acc * factor + term
            elif conditional_operator == "<" and acc < limit:
                acc = acc * factor + term
        else:
            acc = acc * factor + term
    return acc


def part2():
    targets = [(2026, 2026)]
    for instruction in reversed(program):
        targets = expand(targets, instruction)
    return sum(upper - lower + 1 for lower, upper in targets)


print("ANSWER PART 1:", part1())
print("ANSWER PART 2:", part2())
