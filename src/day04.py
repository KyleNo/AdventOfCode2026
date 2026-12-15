

with open("../input/input04.txt") as f:
    lines = f.read().strip().split("\n")

def can_make_pattern(pattern, k):
    vals = [None for _ in range(k)]
    for i, ch in enumerate(pattern):
        if ch != "?" and vals[i%k] is None:
            vals[i%k] = ch
        elif ch != "?" and vals[i%k] != ch:
            return False
    return True

def smallest_instr(pattern):
    for i in range(1, len(pattern)):
        if can_make_pattern(pattern, i):
            return i
    return len(pattern)

def part1():
    total = 0
    for line in lines:
        total += smallest_instr(line)
    print(total)

def part2():
    pattern = "".join(lines)
    print(smallest_instr(pattern))

def main():
    part1()
    part2()

if __name__ == "__main__":
    main()