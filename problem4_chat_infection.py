"""Problem 4 - Chat Thread Infection / findTime (Harini K, 1GA24AI020)

The conversation is stored in arrays "left" and "right" (a linked list).
A queue holds the infected threads that are still alive.  In every second:
  1. each queued thread that has a left neighbour marks that neighbour,
  2. all marked threads are unlinked together (simultaneous termination),
  3. marked threads are dropped from the queue.
The process ends when nothing was marked.  Every marked thread is removed
only once, so the whole run costs O(n).
"""
import sys


def find_time(conversation, infected):
    size = len(conversation)
    left = [i - 1 for i in range(size)]
    right = [i + 1 for i in range(size)]
    queue = [i for i in range(size) if conversation[i] == infected]
    seconds = 0

    while True:
        marked = {left[i] for i in queue if left[i] >= 0}
        if not marked:
            break
        seconds += 1
        for node in marked:
            a, b = left[node], right[node]
            if a >= 0:
                right[a] = b
            if b < size:
                left[b] = a
        queue = [i for i in queue if i not in marked]
    return seconds


def run():
    tokens = sys.stdin.read().split()
    print(find_time(tokens[0], tokens[1]))


if __name__ == "__main__":
    run()
