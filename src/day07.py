import re
from collections import defaultdict
from sympy import Matrix


with open("../input/input07.txt") as f:
    lines = f.read().strip().split("\n")

class Vec2:
    def __init__(self, x, y):
        self.x = int(x)
        self.y = int(y)

    def __add__(self, other):
        return Vec2(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vec2(self.x - other.x, self.y - other.y)

    def __neg__(self):
        return Vec2(-self.x, -self.y)

    def avg(self, other):
        return Vec2((self.x + other.x) // 2, (self.y + other.y) // 2)

    def mul(self, m):
        return Vec2(self.x * m, self.y * m)

    def __repr__(self):
        return f"Vec2({self.x}, {self.y})"

    def __hash__(self):
        return hash((self.x,self.y))

def get_instr():
    locations = {}
    relatives = defaultdict(list)
    between = defaultdict(list)
    twice_past = defaultdict(list)
    all_locs = set()
    for line in lines:
        if m := re.match(r"(\w+) is at (-?\d+),(-?\d+)", line):
            loc, x, y = m.groups()
            locations[loc] = Vec2(x, y)
            all_locs.add(loc)
        elif m := re.match(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line):
            loc, dx, dy, other = m.groups()
            v = Vec2(dx, dy)
            relatives[loc].append((v, other))
            relatives[other].append((-v, loc))
            all_locs.add(loc)
            all_locs.add(other)
        elif m := re.match(r"(\w+) is between (\w+) and (\w+)", line):
            b, a, c = m.groups()
            between[b].append((a, c))
            twice_past[c].append((a, b))
            twice_past[a].append((c, b))
            all_locs |= {a, b, c}
    return locations, relatives, between, twice_past, all_locs

def find_loc(loc, locs, rels, bets, twis, visited):
    if loc in locs:
        return locs[loc]
    if loc in visited:
        return None
    visited.add(loc)
    for v, other in rels[loc]:
        r = find_loc(other, locs, rels, bets, twis, visited)
        if r is not None:
            locs[loc] = r + v
            return locs[loc]
    for a, c in bets[loc]:
        ra = find_loc(a, locs, rels, bets, twis, visited)
        rc = find_loc(c, locs, rels, bets, twis, visited)
        if ra is not None and rc is not None:
            locs[loc] = ra.avg(rc)
            return locs[loc]
    for a, b in twis[loc]:
        ra = find_loc(a, locs, rels, bets, twis, visited)
        rb = find_loc(b, locs, rels, bets, twis, visited)
        if ra is not None and rb is not None:
            locs[loc] = rb.mul(2) - ra
            return locs[loc]
    return None

def part1():
    locations, relatives, between, twice_past, all_locs = get_instr()
    searching = set()
    v = find_loc("SHOVEL", locations, relatives, between, twice_past, searching)
    print(f"{v.x},{v.y}")


def get_instr2():
    relatives = defaultdict(list)
    between = defaultdict(list)
    for line in lines:
        if m := re.match(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line):
            loc, dx, dy, other = m.groups()
            v = Vec2(dx, dy)
            relatives[loc].append((v, other))
        elif m := re.match(r"(\w+) is between (\w+) and (\w+)", line):
            b, a, c = m.groups()
            between[b].append((a, c))
    return relatives, between

def solve_component(locations, found, notfound, nfi, component):
    if component == "x":
        get_cmp = lambda v: v.x
    else:
        get_cmp = lambda v: v.y
    rels, bets = get_instr2()
    relations = []
    ri = 0
    for a, li in rels.items():
        for diff, b in li:
            if a in found:
                continue
            layer = [0 for _ in range(len(notfound) + 1)]
            ai = nfi[a]
            bi = nfi[b]
            layer[ai] = 1
            layer[bi] = -1
            layer[-1] = get_cmp(diff)
            relations.append(layer)

    for b, li in bets.items():
        for a, c in li:
            known_c = sum(x in found for x in (a, b, c))
            ai = nfi.get(a, None)
            bi = nfi.get(b, None)
            ci = nfi.get(c, None)
            layer = [0 for _ in range(len(notfound) + 1)]
            if known_c >= 2:
                continue
            if known_c == 0:
                layer[ai] = 1
                layer[bi] = -2
                layer[ci] = 1
                ri += 1
            elif a in found:
                layer[bi] = -2
                layer[ci] = 1
                layer[-1] = -get_cmp(locations[a])
            elif c in found:
                layer[bi] = -2
                layer[ai] = 1
                layer[-1] = -get_cmp(locations[c])
            else:
                layer[ci] = 1
                layer[ai] = 1
                layer[-1] = 2 * get_cmp(locations[b])
            relations.append(layer)

    M = Matrix(relations)
    rref_matrix, pivots = M.rref()
    rref = rref_matrix.tolist()
    xi = nfi["X"]
    for row in rref:
        if row[xi] != 0 and all(j == xi or row[j] == 0 for j in range(len(row) - 1)):
            return(row[-1])

def part2():
    locations, relatives, between, twice_past, all_locs = get_instr()

    for loc in all_locs:
        find_loc(loc, locations, relatives, between, twice_past, set())

    found = set(locations)
    notfound = all_locs - found

    nfs = sorted(notfound)
    nfi = {var: i for i, var in enumerate(nfs)}

    x = solve_component(locations, found, notfound, nfi, "x")
    y = solve_component(locations, found, notfound, nfi, "y")

    print(f"{x},{y}")


def main():
    part1()
    part2()

if __name__ == "__main__":
    main()