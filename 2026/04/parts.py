def can_produce(pre, post):
    for i, c in enumerate(post):
        prec = pre[i % len(pre)]
        if c != "?" and prec != "?" and c != prec:
            return False
    pre = [*pre]
    for i, c in enumerate(post):
        if c != "?":
            prec = pre[i % len(pre)]
            if prec == "?":
                pre[i % len(pre)] = c
            elif prec != c:
                return False
    return True


def find(barcode):
    for i in range(1, len(barcode) + 1):
        post = barcode[i:]
        pre = barcode[:i]
        if can_produce(pre, post):
            return i
    assert False


assert can_produce(
    "rro???g?g?????r?", "??????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"
)
assert not can_produce("?", "?obgr??")
assert (
    find("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r") == 16
)
assert find("ggr???o")


def part1():
    return sum(find(line.strip()) for line in open("input.txt"))


def part2():
    return find("".join(line.strip() for line in open("input.txt")))


print("ANSWER PART 1:", part1())
print("ANSWER PART 2:", part2())
