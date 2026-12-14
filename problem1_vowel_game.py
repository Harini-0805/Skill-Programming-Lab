"""Problem 1 - Substring Removal Game (Harini K, 1GA24AI020)

Observation: Alex (odd-vowel substrings) only needs one vowel to be
present in the dataset.
  * total vowels odd  -> Alex deletes everything in his first move.
  * total vowels even and > 0 -> Alex deletes a piece holding exactly one
    vowel; the leftover vowel total is odd and every move of Chris keeps
    it odd, so Alex eventually deletes the rest and makes the last move.
  * total vowels == 0 -> Alex cannot move, so Chris is declared the winner.
"""
import sys

VOWELS = frozenset("aeiou")


def decide(text):
    """Return the name of the winning engineer for one dataset string."""
    return "Alex" if VOWELS.intersection(text) else "Chris"


def run():
    tokens = sys.stdin.read().split()
    count = int(tokens[0])
    results = [decide(word) for word in tokens[1:count + 1]]
    print("\n".join(results))


if __name__ == "__main__":
    run()
