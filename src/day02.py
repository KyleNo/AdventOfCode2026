from collections import Counter

with open("../input/input02.txt") as f:
    lines = f.read().strip().split("\n")

def get_dists():
    pattern = "roygbv"
    pi = 0
    lp = len(pattern)
    dists = {}

    for i in range(lp):
        for j in range(lp):
            if j == 0:
                dists[(pattern[i], pattern[(i + j) % lp])] = 6
            else:
                dists[(pattern[i], pattern[(i + j) % lp])] = j
    return dists

def part1():
    dists = get_dists()

    prog = lines[0]
    prev = "r"
    total = 0
    for ch in prog:
        total += dists[(prev, ch)]
        prev = ch
    print(total)

def part2():
    dists = get_dists()
    c = Counter(lines[0])
    # c = Counter("roygbvroygbvroygbv")
    _order = "rvbgyo"
    order = list(_order)
    for ch in _order:
        if ch not in c:
            order.remove(ch)
    tot = 6 * c[order[0]]
    for i in range(1, len(order)):
        tot += dists[(order[i-1], order[i])]
        tot += 6 * (c[order[i]] - 1)
    print(tot)


def main():
    part1()
    part2()

if __name__ == "__main__":
    main()