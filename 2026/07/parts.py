from fractions import Fraction


def parse(index):
    equations = []
    for line in open("input.txt"):
        line = line.strip()
        left, instr = line.split(" ", 1)
        if not line:
            continue
        if "is at " in instr:
            _, _, values = instr.split()
            values = values.split(",")
            # left = constant
            equations.append(({left: 1}, int(values[index])))
        elif "is between " in instr:
            _, _, a, _, b = instr.split()
            # left - 1/2a - 1/2b == 0
            equations.append(
                ({left: 1, a: Fraction(-1, 2), b: Fraction(-1, 2)}, Fraction(0, 1))
            )
        elif " from " in instr:
            _, values, _, right = instr.split()
            values = values.split(",")
            # left - right = constant
            equations.append(({left: 1, right: -1}, int(values[index]) * 1))
    return equations


def solve(equations):
    rows = {}

    # Gaussian elimination
    for row, value in equations:
        row = row.copy()

        while row:
            var = min(row)
            factor = row[var]

            if var not in rows:
                rows[var] = (
                    {k: Fraction(v, factor) for k, v in row.items()},
                    Fraction(value, factor),
                )
                break

            other, constant = rows[var]

            for k, v in other.items():
                row[k] = row.get(k, 0) - factor * v

                if row[k] == 0:
                    del row[k]

            value -= factor * constant

    # Symbolic back substitution
    known = {}
    unknown = {}

    for var in sorted(rows, reverse=True):
        row, value = rows[var]
        row = row.copy()

        del row[var]

        for k in sorted(row):
            if k not in rows:
                continue

            factor = row.pop(k)
            other, constant = rows[k]

            for name, coefficient in other.items():
                if name == k:
                    continue

                row[name] = row.get(name, 0) - factor * coefficient

                if row[name] == 0:
                    del row[name]

            value -= factor * constant

        rows[var] = ({var: 1, **row}, value)

        if not row:
            known[var] = value
        else:
            unknown[var] = row, value

    return known, unknown


parsed_x = parse(0)
solved_x, _ = solve(parsed_x)
parsed_y = parse(1)
solved_y, _ = solve(parsed_y)

print("ANSWER PART 1:", f"{solved_x['SHOVEL']},{solved_y['SHOVEL']}")
print("ANSWER PART 2:", f"{solved_x['X']},{solved_y['X']}")
