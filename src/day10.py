import math
from collections import deque
from heapq import heappop, heappush

with open("../input/input10.txt") as f:
    regions = f.read().strip().split("\n\n")

dirs = ((1, 0), (0, 1), (-1, 0), (0, -1))

def get_grid(region):
    grid = []
    for line in region.split("\n"):
        grid.append(list(line))
    return grid

def bfs(grid, i, j):
    dq = deque([(i, j)])
    visited = set()
    steps = 0
    while dq:
        steps += 1
        for _ in range(len(dq)):
            i, j = dq.popleft()
            for di, dj in dirs:
                ii, jj = i + di, j + dj
                if (ii, jj) in visited:
                    continue
                if grid[ii][jj] == ".":
                    dq.append((ii, jj))
                    visited.add((ii, jj))
                elif grid[ii][jj] == "S":
                    return steps
    return math.inf

def bfs_region(region):
    grid = get_grid(region)
    h, w = len(grid), len(grid[0])
    total = 0
    for i in range(h):
        for j in range(w):
            if grid[i][j] == "@":
                total += bfs(grid, i, j)
    return total

def part1():
    ans = 1
    for region in regions:
        ans *= bfs_region(region)
    print(ans)

def find_end(grid, i, j):
    s = [(i, j)]
    visited = {(i, j)}
    while s:
        i, j = s.pop()
        for di, dj in dirs:
            ii, jj = i + di, j + dj
            if (ii, jj) in visited:
                continue
            if grid[ii][jj] == ".":
                s.append((ii, jj))
                visited.add((ii, jj))
            elif grid[ii][jj] == "S":
                return ii, jj

def get_heuristic_dict(grid, end):
    heuristic_dict = {end: 0}
    dq = deque([end])
    steps = 0
    while dq:
        steps += 1
        for _ in range(len(dq)):
            i, j = dq.popleft()
            for di, dj in dirs:
                ii, jj = i + di, j + dj
                if (ii, jj) in heuristic_dict:
                    continue
                if grid[ii][jj] != "#":
                    dq.append((ii, jj))
                    heuristic_dict[(ii, jj)] = steps
    return heuristic_dict

def heuristic(positions, heuristic_dicts):
    return max(hd[pos] for pos, hd in zip(positions, heuristic_dicts))

def astar_region(region):
    grid = get_grid(region)
    h, w = len(grid), len(grid[0])
    positions = []
    ends = []
    heuristic_dicts = []
    for i in range(h):
        for j in range(w):
            if grid[i][j] == "@":
                end = find_end(grid, i, j)
                positions.append((i, j))
                ends.append(end)
                heuristic_dicts.append(get_heuristic_dict(grid, end))
    if len(positions) == 1:
        return bfs(grid, *(positions[0]))
    positions = tuple(positions)
    costs = {positions: 0}
    heap = [(heuristic(positions, heuristic_dicts), 0, positions)]
    while heap:
        est_dist, cost, positions = heappop(heap)
        if cost > costs[positions]:
            continue
        if all(pos == end for pos, end in zip(positions, ends)):
            return cost
        for di, dj in dirs:
            new_positions = []
            for i, j in positions:
                ii, jj = i + di, j + dj
                if grid[ii][jj] == "#":
                    new_positions.append((i, j))
                else:
                    new_positions.append((ii, jj))
            new_positions = tuple(new_positions)
            new_cost = cost + 1
            if new_cost < costs.get(new_positions, math.inf):
                costs[new_positions] = new_cost
                heappush(heap, (new_cost + heuristic(new_positions, heuristic_dicts), new_cost, new_positions))
    return -math.inf


def part2():
    ans = 1
    for region in regions:
        ans *= astar_region(region)
    print(ans)

def main():
    part1()
    part2()

if __name__ == "__main__":
    main()