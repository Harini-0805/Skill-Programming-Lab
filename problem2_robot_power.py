"""Problem 2 - Robot Power Equalization (Harini K, 1GA24AI020)

After sorting, the best common level is any value between the two middle
robots.  Pairing the i-th smallest with the i-th largest robot, each pair
needs (largest - smallest) minutes no matter where the target lies between
them, so the answer is the sum of those pair gaps.
"""
import sys


def equalize(power):
    ordered = sorted(power)
    low, high = 0, len(ordered) - 1
    minutes = 0
    while low < high:
        minutes += ordered[high] - ordered[low]
        low += 1
        high -= 1
    return minutes


def run():
    tokens = sys.stdin.read().split()
    n = int(tokens[0])
    levels = [int(x) for x in tokens[1:n + 1]]
    print(equalize(levels))


if __name__ == "__main__":
    run()
