import re

with open("../input/input05.txt") as f:
    lines = f.read().strip().split("\n")

def apply_cmd(cmd, n):
    cmd = re.sub(r"[\[\]]", "", cmd)
    if cmd.isdigit():
        return int(str(n) + cmd)
    elif cmd[0] == "*":
        return n * int(cmd[1:])
    elif cmd[0] == r"/":
        return n // int(cmd[1:])
    elif "->" in cmd:
        a, b = re.split(r"->", cmd)
        s = str(n)
        return int(re.sub(a, b, s))
    elif cmd == "oct":
        return int(oct(n)[2:])
    elif cmd == "bksp":
        if n < 10:
            return 0
        return int(str(n)[:-1])
    else:
        raise ValueError("Bad cmd")

def dfs(n, cmds, res, left):
    if left == 0:
        return
    for cmd in cmds:
        nn = apply_cmd(cmd, n)
        res.add(nn)
        dfs(nn, cmds, res, left-1)

def part1():
    res = set()
    cmds = re.findall(r"\[[^\[]*]", lines[0])
    n = 0
    res.add(n)
    dfs(n, cmds, res, 3)
    print(sum(res))

def part2():
    res = set()
    cmds = re.findall(r"\[[^\[]*]", lines[0])
    n = 0
    res.add(n)
    stack = [n]
    while stack:
        n = stack.pop()
        for cmd in cmds:
            nn = apply_cmd(cmd, n)
            if nn > 9999 or nn in res:
                continue
            res.add(nn)
            stack.append(nn)
    print(sum(res))

def main():
    part1()
    part2()

if __name__ == "__main__":
    main()