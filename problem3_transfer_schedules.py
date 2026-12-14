"""Problem 3 - Non-Overlapping File Transfers (Harini K, 1GA24AI020)

Greedy with a min-heap, like assigning meeting rooms.  Transfers are taken
in order of start time.  A schedule can take a new transfer [c, d] only if
its last transfer ended at b with c >= b + 2 (c <= b + 1 counts as an
overlap).  The heap keeps the end time of every schedule created so far;
if the earliest-ending schedule is free we reuse it, otherwise we open a
new one.  The heap size at the end is the answer.
"""
import sys
import heapq


def schedules_needed(transfers):
    transfers = sorted(transfers)
    ends = []                       # min-heap of last end time per schedule
    for start, finish in transfers:
        if ends and start >= ends[0] + 2:
            heapq.heapreplace(ends, finish)
        else:
            heapq.heappush(ends, finish)
    return len(ends)


def run():
    tokens = sys.stdin.read().split()
    n = int(tokens[0])
    numbers = [int(x) for x in tokens[2:2 + 2 * n]]
    pairs = list(zip(numbers[0::2], numbers[1::2]))
    print(schedules_needed(pairs))


if __name__ == "__main__":
    run()
