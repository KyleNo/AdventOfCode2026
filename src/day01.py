from collections import Counter
from operator import mul
from functools import reduce

with open("../input/input01.txt") as f:
    lines = f.read().strip().split("\n")

ids = [int(line) for line in lines]
c = Counter(ids)

top3 = c.most_common(3)
bot3 = c.most_common()[-3:]

print(reduce(mul, (t[0] for t in top3), 1))
print(reduce(mul, (t[0] for t in bot3), 1))