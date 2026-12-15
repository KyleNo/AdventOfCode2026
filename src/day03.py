from collections import defaultdict

with open("../input/input03.txt") as f:
    lines = f.read().strip().split("\n")

def get_rows_points():
    rows = defaultdict(set)
    points = set()
    for i, line in enumerate(lines):
        for j, ch in enumerate(line):
            if ch == "#":
                rows[i].add(j)
                points.add((i, j))
    return rows, points

def part1():
    total = 0
    rows, points = get_rows_points()
    for r, row in rows.items():
        row = list(sorted(row))
        for i in range(len(row)):
            for j in range(i+1, len(row)):
                s = row[j] - row[i]
                if (r+s, row[i]) in points and (r+s, row[j]) in points:
                    total += 1
    print(total)

def part2():
    total = 0
    rows, points = get_rows_points()
    for p1 in points:
        for p2 in points:
            if p1 == p2:
                continue
            dy = p1[0]-p2[0]
            dx = p1[1]-p2[1]
            p3 = (p2[0]-dx, p2[1]+dy)
            p4 = (p3[0]+dy, p3[1]+dx)
            if p3 in points and p4 in points:
                total += 1
    print(total//4)

def main():
    part1()
    part2()

if __name__ == "__main__":
    main()