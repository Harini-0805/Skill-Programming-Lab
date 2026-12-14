"""Problem 5 - Integer to Roman (Harini K, 1GA24AI020)

Place-value method: split the number into thousands, hundreds, tens and
ones and look each digit up in a table of ready-made Roman strings.
"""
import sys

THOUSANDS = ["", "M"]
HUNDREDS = ["", "C", "CC", "CCC", "CD", "D", "DC", "DCC", "DCCC", "CM"]
TENS = ["", "X", "XX", "XXX", "XL", "L", "LX", "LXX", "LXXX", "XC"]
ONES = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]


def roman(value):
    return (THOUSANDS[value // 1000] + HUNDREDS[value // 100 % 10]
            + TENS[value // 10 % 10] + ONES[value % 10])


def run():
    tokens = sys.stdin.read().split()
    n = int(tokens[0])
    for item in tokens[1:n + 1]:
        print(roman(int(item)))


if __name__ == "__main__":
    run()
