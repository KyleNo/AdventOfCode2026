from collections import defaultdict, deque
from math import sqrt

with open("../input/input06.txt") as f:
    lines = f.read().strip().split("\n")

def get_graph():
    g = defaultdict(set)
    for line in lines:
        l, r = line.split("-")
        rs = r.split(",")
        l = int(l)
        for r in rs:
            r = int(r)
            g[l].add(r)
            g[r].add(l)
    return g

def find_node_dist_k(g, start, k):
    dq = deque([start])
    visited = {start}
    for i in range(k):
        for _ in range(len(dq)):
            node = dq.popleft()
            for neigh in g[node]:
                if neigh not in visited:
                    visited.add(neigh)
                    dq.append(neigh)
    return set(dq)

def find_edge(g, start):
    edge = [start]
    cur = list(g[start])[0]
    edge.append(cur)
    visited = {start, cur}
    while len(g[cur]) > 2:
        for neigh in g[cur]:
            if len(g[neigh]) < 4 and neigh not in visited:
                visited.add(neigh)
                edge.append(neigh)
                cur = neigh
                break
    return edge

def make_grid(g, edge):
    dq = deque(edge)
    visited = set(edge)
    grid = [edge]
    while dq:
        row = []
        for _ in range(len(dq)):
            node = dq.popleft()
            for neigh in g[node]:
                if neigh not in visited:
                    visited.add(neigh)
                    row.append(neigh)
                    dq.append(neigh)
        grid.append(row)
    grid.pop()
    return grid

def get_lookup(grid):
    d = {}
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            d[grid[i][j]] = (i, j)
    return d

def check_orientation(lookup, known):
    for i in range(1, 3):
        for j in range(i+1, 4):
            if known[i][0] - known[j][0] != lookup[i][0] - lookup[j][0] or \
                known[i][1] - known[j][1] != lookup[i][1] - lookup[j][1]:
                return False
    return True

def rotate(grid):
    h = len(grid)
    new_grid = [[None for _ in range(h)] for _ in range(h)]
    for i in range(h):
        for j in range(h):
            new_grid[j][h-i-1] = grid[i][j]
    return new_grid

def flip(grid):
    for i in range(len(grid)):
        grid[i].reverse()
    return grid

def print_grid(grid):
    for row in grid:
        print(row)
    print()

def find_correct_orientation(grid, known):
    for _ in range(4):
        grid = rotate(grid)
        lookup = get_lookup(grid)
        if check_orientation(lookup, known):
            return grid
    grid = flip(grid)
    for _ in range(4):
        grid = rotate(grid)
        lookup = get_lookup(grid)
        if check_orientation(lookup, known):
            return grid
    return None


def part1():
    g = get_graph()
    corners = []
    for i, js in g.items():
        if len(js) == 2:
            corners.append(i)
    n = len(g)
    s = int(sqrt(n)+0.1) - 1
    st = set(g.keys())
    for c in corners[:3]:
        st &= find_node_dist_k(g, c, s)
    center = st.pop()
    print(center)
    return g, corners, center, s

def part2():
    g, corners, center, s = part1()
    known_coords = {
        1: (47,30),
        2: (29,59),
        3: (56,35)
    }
    c1 = corners[0]
    edge = find_edge(g, c1)
    grid = make_grid(g, edge)
    grid = find_correct_orientation(grid, known_coords)
    lookup = get_lookup(grid)
    offset = (known_coords[1][0] - lookup[1][0], known_coords[1][1] - lookup[1][1])
    ans = (lookup[2026][0] + offset[0], lookup[2026][1] + offset[1])
    print(ans)


def main():
    # part1()
    part2()


if __name__ == "__main__":
    main()