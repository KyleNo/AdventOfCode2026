import re
from collections import deque, defaultdict
from enum import Enum, auto
# from heapq import heappop, heappush
from pqdict import pqdict

with open("../input/input12.txt") as f:
    room_strs = f.read().strip().split("\n\n\n")
    rooms = {}
    for room_str in room_strs:
        _name, rec, mun = room_str.split("\n\n")
        name = re.match(r"Room \"(\w)\":", _name).group(1)
        rec = rec.split("\n")
        mun = mun.split("\n")
        rooms[name] = (rec, mun)

h = w = len(rooms["T"][1])

dirs = ((1, 0), (0, 1), (-1, 0), (0, -1))

m = h//2
entrances = {(m, 0), (0, m), (h - 1, m), (m, h - 1)}


def in_range(i, j):
    return 0 <= i < h and 0 <= j < w

class Side(Enum):
    Top = auto()
    Left = auto()
    Bottom = auto()
    Right = auto()

coord_to_side = {
    (0, m): Side.Top,
    (m, 0): Side.Left,
    (h - 1, m): Side.Bottom,
    (m, h - 1): Side.Right
}

side_to_coord = {side: coord for coord, side in coord_to_side.items()}

dir_from_side = {
    Side.Top:    (-1, 0),
    Side.Bottom: (1, 0),
    Side.Left:   (0, -1),
    Side.Right:  (0, 1)
}

opposite_side = {
    Side.Top: Side.Bottom,
    Side.Bottom: Side.Top,
    Side.Left: Side.Right,
    Side.Right: Side.Left
}

fs = frozenset

box_chars = {
    fs([Side.Left, Side.Right]):   "─",
    fs([Side.Top, Side.Bottom]):   "│",
    fs([Side.Right, Side.Bottom]): "┌",
    fs([Side.Left, Side.Bottom]):  "┐",
    fs([Side.Right, Side.Top]): "└",
    fs([Side.Left, Side.Top]):  "┘",
    fs([Side.Top, Side.Right, Side.Bottom]):  "├",
    fs([Side.Top, Side.Left, Side.Bottom]):   "┤",
    fs([Side.Left, Side.Right, Side.Top]):    "┴",
    fs([Side.Left, Side.Right, Side.Bottom]): "┬",
    fs([Side.Top, Side.Left, Side.Bottom, Side.Right]): "┼",
    fs(): " "
}

"""
Notes:
recursively expand rooms n=8 times. Then mundane expand those.
Find the length of the shortest path from the left side to the right side.

womp womp all rooms happen to only have entrances on the middle

calculate the distances between each side center
"""


def find_mundane_conn():
    g = defaultdict(lambda: defaultdict(dict))
    for rn, (rec, mun) in rooms.items():
        # create an empty dict
        g[rn]
        for i, j in entrances:
            dq = deque([(i, j)])
            dist = 0
            visited = {(i, j)}
            while dq:
                dist += 1
                for _ in range(len(dq)):
                    _i, _j = dq.popleft()
                    for di, dj in dirs:
                        ii, jj = _i+di, _j+dj
                        if (ii, jj) in visited or not in_range(ii, jj) or mun[ii][jj] == "#":
                            continue
                        visited.add((ii, jj))
                        if (ii, jj) in entrances:
                            g[rn][coord_to_side[(i, j)]][coord_to_side[(ii, jj)]] = dist
                            continue
                        dq.append((ii, jj))
    return g

def visualize_rooms(g):
    for rn, (rec, mun) in rooms.items():
        print(f"Room {rn}:")
        for line in rec:
            row = []
            for ch in line:
                row.append(box_chars[fs(g[ch].keys())])
            print("".join(row))
        print()

def print_conns(g):
    for rn, d in g.items():
        print("room:", rn)
        for side, d2 in d.items():
            for other_side, dist in d2.items():
                print(f"{side} --{dist}--> {other_side}")
        print()

def build_new_graph(g):
    g2 = defaultdict(lambda: defaultdict(dict))
    for rn, (rec, mun) in rooms.items():
        g2[rn]
        for u in Side:
            dists = {}
            start = side_to_coord[u]
            pq = pqdict()
            pq[(start, u)] = 0
            dists[(start, u)] = 0

            # dijkstra's with a proper priority queue that has key updates
            while pq:
                key = pq.pop()
                (i, j), side = key
                local_room = rec[i][j]
                # local room side-to-side costs
                lrd = g[local_room]
                for other in Side:
                    if other == side:
                        continue
                    if side not in lrd or other not in lrd[side]:
                        continue
                    dist = dists[key] + lrd[side][other]
                    if ((i, j), other) not in dists or dist < dists[((i, j), other)]:
                        dists[((i, j), other)] = dist
                        pq[((i, j), other)] = dist
                di, dj = dir_from_side[side]
                ii, jj = i+di, j+dj
                opp = opposite_side[side]
                nk = ((ii, jj), opp)
                # dist + 1 for stepping between doors
                if in_range(ii, jj) and (nk not in dists or dists[key] + 1 < dists[nk]):
                    dists[nk] = dists[key] + 1
                    pq[nk] = dists[key] + 1
            for v in Side:
                if u == v:
                    continue
                coord = side_to_coord[v]
                if (coord, v) in dists:
                    g2[rn][u][v] = dists[(coord, v)]
    return g2


def part1():
    find_mundane_conn()
    g = find_mundane_conn()
    # print_conns(g)
    for _ in range(9):
        g = build_new_graph(g)
    print(g["T"][Side.Left][Side.Right])


def main():
    part1()

if __name__ == "__main__":
    main()