from enum import Enum, auto
from typing import List

with open("../input/input09.txt") as f:
    lines = f.read().strip().split("\n")

h = len(lines)
w = len(lines[0])
hh = h+2
ww = w+2

class Dir(Enum):
    Up = (-1, 0)
    Down = (1, 0)
    Left = (0, -1)
    Right = (0, 1)

diff_to_dir = {_dir.value: _dir for _dir in Dir}

opposite = {
    Dir.Up : Dir.Down,
    Dir.Down : Dir.Up,
    Dir.Left : Dir.Right,
    Dir.Right : Dir.Left
}

shapes = {
    "#": [],
    ".": [Dir.Up, Dir.Down, Dir.Left, Dir.Right],
    "|": [Dir.Up, Dir.Down],
    "-": [Dir.Left, Dir.Right],
    "F": [Dir.Down, Dir.Right],
    "7": [Dir.Down, Dir.Left],
    "L": [Dir.Up, Dir.Right],
    "J": [Dir.Up, Dir.Left]
}

valid_traces = {"F", "J", "L", "7", "|", "-"}

pretty = {
    "F" : "┌",
    "J" : "┘",
    "L" : "└",
    "7" : "┐",
    "-" : "─",
    "|" : "│",
    "#" : "▒",
    "." : "·"
}

inv_shapes = {frozenset(dirs) : shape for shape, dirs in shapes.items()}

def get_shape_char(dirs):
    return inv_shapes[frozenset(dirs)]

timings = {
    "#": 0,
    ".": 0,
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}

class Trace:
    def __init__(self, shape):
        self.shape = shape
        self.dirs = set(shapes[shape])

def move(pos, direction):
    r, c = pos
    dr, dc = direction.value
    return r+dr, c+dc

def get_grid():
    grid = []
    for line in lines:
        row = []
        for ch in line:
            row.append(Trace(ch))
        grid.append(row)
    return grid

def in_range(i, j):
    return 0 <= i < h and 0 <= j < w

def try_deduction(grid):
    changed = False
    for i in range(h):
        for j in range(w):
            trace = grid[i][j]
            if trace.shape != ".":
                continue
            for direc in list(trace.dirs):
                ii, jj = move((i, j), direc)
                if not in_range(ii, jj) or opposite[direc] not in grid[ii][jj].dirs:
                    trace.dirs.remove(direc)
                    changed = True
            if len(trace.dirs) == 2:
                trace.shape = get_shape_char(trace.dirs)
            entering = []
            for direc in list(trace.dirs):
                ii, jj = move((i, j), direc)
                if grid[ii][jj].shape in valid_traces:
                    entering.append(direc)
            if len(entering) == 2:
                trace.dirs = set(entering)
                trace.shape = get_shape_char(trace.dirs)
                changed = True
    return changed

def calculate_time(grid):
    tot = 0
    for i in range(h):
        for j in range(w):
            position_factor = 1 + i + 1000*j
            tot += timings[grid[i][j].shape] * position_factor
    return tot

def print_grid(grid):
    for row in grid:
        print("".join(trace.shape for trace in row))
    print()

def print_grid2(grid):
    for row in grid:
        print("".join(shape for shape in row))
    print()

def pprint_grid(grid):
    for row in grid:
        print("".join(pretty[trace.shape] for trace in row))
    print()

def pprint_grid2(grid):
    for row in grid:
        print("".join(pretty[shape] for shape in row))
    print()

def count_missing(grid):
    return sum(sum(trace.shape == "." for trace in row) for row in grid)

def isl_dfs(grid, island, i, j):
    for direc in Dir:
        ii, jj = move((i, j), direc)
        if in_range(ii, jj) and grid[ii][jj].shape == "." and (ii, jj) not in island:
            island.add((ii, jj))
            isl_dfs(grid, island, ii, jj)

def get_islands(grid):
    islands = []
    visited = set()
    for i in range(h):
        for j in range(w):
            if grid[i][j].shape == "." and (i, j) not in visited:
                island = {(i, j)}
                isl_dfs(grid, island, i, j)
                visited |= island
                islands.append(island)
    return islands

def old_bt(grid, cells, idx):
    if idx == len(cells):
        return True
    i, j = cells[idx]
    trace = grid[i][j]
    for shape in valid_traces:
        dirs = set(shapes[shape])
        if not dirs.issubset(trace.dirs):
            continue
        good = True
        for direc in dirs:
            ii, jj = move((i, j), direc)
            if not in_range(ii, jj) or opposite[direc] not in grid[ii][jj].dirs:
                good = False
                break
        if not good:
            continue
        for direc in set(Dir) - dirs:
            ii, jj = move((i, j), direc)
            if in_range(ii, jj) and grid[ii][jj].shape != "." and opposite[direc] in grid[ii][jj].dirs:
                good = False
                break
        if not good:
            continue
        old_dirs = trace.dirs
        trace.shape = shape
        trace.dirs = dirs
        if old_bt(grid, cells, idx+1):
            return True
        trace.shape = "."
        trace.dirs = old_dirs
    return False


# keep a dictionary of each pair of loop ends
# when backtracking, check if a pair is connected (and there is more than one pair left)
# if so, the connection is invalid.

# find_pair should trace along the path until it reaches an endpoint and return it
def find_pair(grid, cur, prev):
    i, j = cur
    visited = {prev, cur}
    # print("Finding pair for:", prev, grid[prev[0]][prev[1]].shape, grid[i][j].shape)
    while grid[i][j].shape != ".":
        # print(grid[i][j].shape, grid[i][j].dirs)
        for direc in grid[i][j].dirs:
            ii, jj = move((i, j), direc)
            if (ii, jj) not in visited:
                visited.add((ii, jj))
                prev = (i, j)
                i, j = ii, jj
                break
    return (i, j), prev


# get the dictionary of pairs
def get_pairs(grid: List[List[Trace]]):
    pairs = {}
    for i in range(h):
        for j in range(w):
            if grid[i][j].shape == "." and (i, j) not in pairs:
                neigh = None
                for direc in grid[i][j].dirs:
                    ii, jj = move((i, j), direc)
                    if grid[ii][jj].shape in valid_traces and opposite[direc] in grid[ii][jj].dirs:
                        neigh = (ii, jj)
                        break
                if neigh is not None:
                    partner, prev_partner = find_pair(grid, neigh, (i, j))
                    pairs[((i, j), neigh)] = partner, prev_partner
                    pairs[(partner, prev_partner)] = ((i, j), neigh)

    return pairs

# surround grid with walls of obstructions
def replace_grid(grid):
    g = [list("#"*(w+2))]
    for row in grid:
        g.append(["#"] + [cell.shape for cell in row] + ["#"])
    g.append(list("#"*(w+2)))
    return g

def calculate_time2(grid):
    tot = 0
    for i in range(h):
        for j in range(w):
            position_factor = 1 + i + 1000*j
            tot += timings[grid[i+1][j+1]] * position_factor
    return tot

# action to take to undo a state change
class UndoOp(Enum):
    RemoveShape = auto()
    AddToPairs = auto()
    RemoveFromPairs = auto()

class Status(Enum):
    Ok = auto()
    Fucked = auto()
    Done = auto()


def get_pointed_to_positions(i, j, shape):
    direcs = shapes[shape]
    ret = []
    for direc in direcs:
        di, dj = direc.value
        ret.append((i+di, j+dj))
    return ret

def try_add_shape(grid, pairs, undo_stack, i, j, shape):
    cur = i, j
    grid[i][j] = shape
    undo_stack.append((UndoOp.RemoveShape, i, j))
    u, v = get_pointed_to_positions(i, j, shape)
    # if (i, j) not in pairs:
    if not any((cur, move(cur, direc)) in pairs for direc in Dir):
        # must be a singleton
        pairs[(u, cur)] = (v, cur)
        pairs[(v, cur)] = (u, cur)
        undo_stack.append((UndoOp.RemoveFromPairs, (u, cur)))
        undo_stack.append((UndoOp.RemoveFromPairs, (v, cur)))
    elif grid[u[0]][u[1]] in valid_traces and grid[v[0]][v[1]] in valid_traces:
        # merge
        # pu <-> u=v <-> pv ==> pu <-> pv
        pu = pairs[(cur, u)]
        pv = pairs[(cur, v)]
        del pairs[(cur, u)]
        undo_stack.append((UndoOp.AddToPairs, (cur, u), pu))
        del pairs[(cur, v)]
        undo_stack.append((UndoOp.AddToPairs, (cur, v), pv))
        pairs[pu] = pv
        undo_stack.append((UndoOp.AddToPairs, pu, (cur, u)))
        pairs[pv] = pu
        undo_stack.append((UndoOp.AddToPairs, pv, (cur, v)))
        if pu[0] == pv[0]:
            if len(pairs) == 2:
                return Status.Done
            return Status.Fucked
    else:
        # extend by one
        u, v = (u, v) if grid[u[0]][u[1]] in valid_traces else (v, u)
        # u is in "F7LJ-|", v=".", cur was a "."
        partner = pairs[(cur, u)]
        del pairs[(cur, u)]
        undo_stack.append((UndoOp.AddToPairs, (cur, u), partner))
        pairs[partner] = (v, cur)
        undo_stack.append((UndoOp.AddToPairs, partner, (cur, u)))
        pairs[(v, cur)] = partner
        undo_stack.append((UndoOp.RemoveFromPairs, (v, cur)))
    for direc in Dir:
        ii, jj = move((i, j), direc)
        r = deduce(grid, pairs, undo_stack, ii, jj)
        if r in {Status.Done, Status.Fucked}:
            return r
    return Status.Ok


def deduce(grid, pairs, undo_stack, i, j):
    if grid[i][j] != ".":
        return Status.Ok
    could_connect = []
    for direc in Dir:
        ii, jj = move((i, j), direc)
        if opposite[direc] in shapes[grid[ii][jj]]:
            could_connect.append(direc)
    if len(could_connect) == 2:
        r = try_add_shape(grid, pairs, undo_stack, i, j, get_shape_char(could_connect))
        return r
    elif len(could_connect) < 2:
        return Status.Fucked
    must_connect = []
    for direc in Dir:
        ii, jj = move((i, j), direc)
        if grid[ii][jj] in valid_traces and opposite[direc] in shapes[grid[ii][jj]]:
            must_connect.append(direc)
    if len(must_connect) == 2:
        r = try_add_shape(grid, pairs, undo_stack, i, j, get_shape_char(must_connect))
        if r in {Status.Done, Status.Fucked}:
            return r
    elif len(must_connect) > 2:
        return Status.Fucked
    return Status.Ok

def undo(grid, pairs, undo_stack):
    for action in undo_stack[::-1]:
        match action[0]:
            case UndoOp.RemoveShape:
                _, i, j = action
                grid[i][j] = "."
            case UndoOp.AddToPairs:
                _, u, v = action
                pairs[u] = v
            case UndoOp.RemoveFromPairs:
                _, u = action
                del pairs[u]

def l1(a, b):
    return abs(a[0][0] - b[0][0]) + abs(a[0][1] - b[0][1])

def get_nearby_pair(pairs):
    p = min(((k, v) for (k, v) in pairs.items()), key=lambda x: l1(x[0], x[1]))
    return p[0]

def bt(grid, pairs):
    cur, nxt = get_nearby_pair(pairs)
    i, j = cur
    di, dj = nxt[0] - cur[0], nxt[1] - cur[1]
    direc = diff_to_dir[(di, dj)]
    for shape in valid_traces:
        if direc in shapes[shape]:
            other_direc = (set(shapes[shape]) - {direc}).pop()
            ii, jj = move(cur, other_direc)
            if opposite[other_direc] not in shapes[grid[ii][jj]]:
                continue
            undo_stack = []
            r = try_add_shape(grid, pairs, undo_stack, i, j, shape)
            if r == Status.Done:
                return r
            if r == Status.Ok:
                r2 = bt(grid, pairs)
                if r2 == Status.Done:
                    return r2
            undo(grid, pairs, undo_stack)
    return Status.Fucked

def fix_pairs(pairs):
    return {((i+1, j+1), (k+1, l+1)): ((m+1, n+1), (o+1, p+1)) for ((i, j), (k, l)), ((m, n), (o, p)) in pairs.items()}

def part1():
    grid = get_grid()
    while try_deduction(grid):
        pass
    print(calculate_time(grid))
    return grid

def part2(grid):
    pairs = get_pairs(grid)
    pairs = fix_pairs(pairs)
    grid = replace_grid(grid)
    r = bt(grid, pairs)
    print(calculate_time2(grid))


#  A----B    C----D
#  A---------D
#

def main():
    grid = part1()
    part2(grid)

if __name__ == "__main__":
    main()