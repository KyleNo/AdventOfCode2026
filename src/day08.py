from math import sqrt

with open("../input/input08.txt") as f:
    lines = f.read().strip().split("\n")


def get_input_params():
    return tuple(line.split(": ")[1] for line in lines)

def brute(seed, start, length):
    i = 1
    seed = list(seed)
    while len(seed) < start + length:
        seed += reversed(seed[i-1:2*i-1])
        i += 1
    return "".join(seed[start:start+length])

def get_letter_at(seed, k):
    n = len(seed)
    if k < n:
        return seed[k]
    # looking at position k, find its group
    # n + 1 + 2 + 3 + 4 + ...
    # find m such that n + m*(m-1)/2 < k < n + m*(m+1)/2
    # 2(k-n) = m^2+m
    # => m = (sqrt(8(k-n)+1)-1)/2
    # approximate m
    m = int((sqrt(8*(k-n)+1)-1)/2+1)
    # adjust as necessary
    while m > 0 and n + m*(m-1)//2 >= k:
        m -= 1
    while k >= n + m*(m+1)//2:
        m += 1
    relpos = k - n - m*(m-1)//2
    return get_letter_at(seed, 2*m-2-relpos)

def dp(seed, start, length):
    return "".join([get_letter_at(seed, i) for i in range(start, start+length)])


def part1(seed, start, length):
    start = int(start)-1
    length = int(length)
    r = brute(seed, start, length)
    print(r)

def part2(seed, start, length):
    start = int(start) - 1 + 100000000000000
    length = int(length)
    r = dp(seed, start, length)
    print(r)

def main():
    params = get_input_params()
    part1(*params)
    part2(*params)

if __name__ == "__main__":
    main()