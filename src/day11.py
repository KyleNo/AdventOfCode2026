import re
from operator import lt, gt
from enum import Enum
from math import inf

with open("../input/input11.txt") as f:
    lines = f.read().strip().split("\n")

symop = {"<": lt, ">": gt}

class Op(Enum):
    Add = 0
    Sub = 1


def part1():
    acc = 2026
    for line in lines:
        if m := re.match(r".*if acc ([<>]) (-?\d+)", line):
            op, c = m.groups()
            if not symop[op](acc, int(c)):
                continue
        if m := re.match(r"acc = acc \+ (-?\d+)", line):
            acc += int(m.group(1))
        elif m := re.match(r"acc = (-?\d+) - acc", line):
            acc = int(m.group(1)) - acc
    print(acc)

def get_cmds():
    cmds = []
    for line in lines:
        cmd = []
        if m := re.match(r".*if acc ([<>]) (-?\d+)", line):
            cmd.append(m.group(1))
            cmd.append(int(m.group(2)))
        if m := re.match(r"acc = acc \+ (-?\d+)", line):
            cmd.append(Op.Add)
            cmd.append(int(m.group(1)))
        elif m := re.match(r"acc = (-?\d+) - acc", line):
            cmd.append(Op.Sub)
            cmd.append(int(m.group(1)))
        cmds.append(tuple(cmd))
    return cmds

def merge_intervals(intervals):
    intervals.sort()
    out = [intervals[0]]
    for l, r in intervals[1:]:
        topl, topr = out[-1]
        if l <= topr:
            out[-1] = (topl, max(r, topr))
        else:
            out.append((l, r))
    return out

def invert_cond_interval(interval):
    # [l, r)
    l, r = interval
    # [-inf, x) -> [x, inf)
    if l == -inf:
        return r, inf
    # [x, inf) -> [-inf, x)
    return -inf, l


def intersect(i1, i2):
    l1, r1 = i1
    l2, r2 = i2
    l = max(l1, l2)
    r = min(r1, r2)
    if l >= r:
        return None
    return l, r


def part2():
    cmds = get_cmds()
    intervals = [(2026, 2027)]
    for cmd in cmds[::-1]:
        if len(cmd) == 4:
            cmp_op, cmp_n, op, n = cmd
            new_intervals = []
            # old interval intersect Not Cond
            # inverted interval intersect Cond

            # if cond is acc > x
            if cmp_op == ">":
                # cond interval is [x+1, inf)
                cond_interval = (cmp_n+1, inf)
            else:
                # cond interval is [-inf, x)
                cond_interval = (-inf, cmp_n)

            not_cond = invert_cond_interval(cond_interval)

            for interval in intervals:
                new_intervals.append(intersect(interval, not_cond))

            if op == Op.Add:
                inverted_intervals = [(l-n, r-n) for l, r in intervals]
            else:
                inverted_intervals = [(-r+n+1, -l+n+1) for l, r in intervals]
            for interval in inverted_intervals:
                new_intervals.append(intersect(interval, cond_interval))
            new_intervals = [interval for interval in new_intervals if interval is not None]
            intervals = merge_intervals(new_intervals)
        else:
            op, n = cmd
            if op == Op.Add:
                intervals = [(l-n, r-n) for l, r in intervals]
            else:
                intervals = [(-r+n+1, -l+n+1) for l, r in intervals]
    print(sum(r-l for l, r in intervals))


def main():
    part1()
    part2()

if __name__ == "__main__":
    main()