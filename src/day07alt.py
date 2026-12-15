import re
from sympy import Matrix


with open("../input/input07.txt") as f:
    lines = f.read().strip().split("\n")


def get_locations():
    all_locs = set()
    for line in lines:
        if m := re.match(r"(\w+) is at (-?\d+),(-?\d+)", line):
            loc, x, y = m.groups()
            all_locs.add(loc)
        elif m := re.match(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line):
            loc, dx, dy, other = m.groups()
            all_locs.add(loc)
            all_locs.add(other)
        elif m := re.match(r"(\w+) is between (\w+) and (\w+)", line):
            b, a, c = m.groups()
            all_locs |= {a, b, c}
    return all_locs

def get_relations():
    xr = []
    yr = []
    all_locs = get_locations()
    row_size = len(all_locs) + 1
    ni = {var: i for i, var in enumerate(sorted(all_locs))}
    for line in lines:
        layerx = [0] * row_size
        layery = [0] * row_size
        if m := re.match(r"(\w+) is at (-?\d+),(-?\d+)", line):
            loc, x, y = m.groups()
            layerx[ni[loc]] = 1
            layerx[-1] = x
            layery[ni[loc]] = 1
            layery[-1] = y
        elif m := re.match(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line):
            loc, dx, dy, other = m.groups()
            layerx[ni[loc]] = 1
            layerx[ni[other]] = -1
            layerx[-1] = dx
            layery[ni[loc]] = 1
            layery[ni[other]] = -1
            layery[-1] = dy
        elif m := re.match(r"(\w+) is between (\w+) and (\w+)", line):
            b, a, c = m.groups()
            # b is between a and c: a+c-2b = 0
            layerx[ni[a]] = 1
            layerx[ni[b]] = -2
            layerx[ni[c]] = 1
            layery[ni[a]] = 1
            layery[ni[b]] = -2
            layery[ni[c]] = 1
        xr.append(layerx)
        yr.append(layery)
    return xr, yr, ni

def solve_system(relation):
    M = Matrix(relation)
    rref_matrix, pivots = M.rref()
    return rref_matrix.tolist()

def get_var_val(ni, rref, var):
    vi = ni[var]
    for row in rref:
        if row[vi] != 0 and all(j == vi or row[j] == 0 for j in range(len(row) - 1)):
            return row[-1]

def part1(ni, rrefx, rrefy):
    print(get_var_val(ni, rrefx, "SHOVEL"), get_var_val(ni, rrefy, "SHOVEL"), sep=",")

def part2(ni, rrefx, rrefy):
    print(get_var_val(ni, rrefx, "X"), get_var_val(ni, rrefy, "X"), sep=",")


def main():
    xr, yr, ni = get_relations()
    rrefx = solve_system(xr)
    rrefy = solve_system(yr)
    part1(ni, rrefx, rrefy)
    part2(ni, rrefx, rrefy)

if __name__ == "__main__":
    main()