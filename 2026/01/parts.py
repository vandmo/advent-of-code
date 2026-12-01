from collections import Counter

crates = Counter(int(line.strip()) for line in open("input.txt")).most_common()

part1 = crates[0][0] * crates[1][0] * crates[2][0]
part2 = crates[-1][0] * crates[-2][0] * crates[-3][0]
print("ANSWER PART 1:", part1)
print("ANSWER PART 2:", part2)
