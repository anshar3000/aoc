from itertools import combinations
import numpy as np


class HashableArray:
    """Hashable wrapper around a numpy array, usable as a set/dict key."""

    __slots__ = ("array",)

    def __init__(self, array):
        self.array = np.asarray(array)

    def __hash__(self):
        return hash(tuple(self.array.tolist()))

    def __eq__(self, other):
        return isinstance(other, HashableArray) and np.array_equal(
            self.array, other.array
        )

    def __add__(self, other):
        if isinstance(other, HashableArray):
            other = other.array
        return HashableArray(self.array + other)

    def __sub__(self, other):
        if isinstance(other, HashableArray):
            other = other.array
        return HashableArray(self.array - other)

    def __iter__(self):
        return iter(self.array)


def part2(text: str):
    pairs = list()
    trees = set()
    count = 0

    for i, line in enumerate(text.split("\n")):
        for k in (k for k, c in enumerate(line) if c == "#"):
            point = HashableArray([i, k])
            pairs.append(point)
            trees.add(point)

    for p0, p1 in combinations(pairs, 2):
        dp = p1 - p0
        dr, dc = tuple(dp)

        # Only count the canonical edge of each square so it is counted once.
        if dc <= 0:
            continue

        rotated = np.array([dc, -dr], dtype=np.int32)

        if (p0 + rotated in trees) and (p1 + rotated in trees):
            count += 1

    return count


def part1(text: str):
    """Count the number of squares in the grid"""
    lines = [[i for i, x in enumerate(line) if x == "#"] for line in text.split("\n")]

    lines_by_pair = dict()
    squares = list()

    for i, line in enumerate(lines):
        for pair in combinations(line, 2):
            lines_by_pair.setdefault(pair, set()).add(i)

    for i, line in enumerate(lines):
        if i == (len(lines) - 1):
            break

        for pair in combinations(line, 2):
            x, y = pair
            if abs(x - y) + i in lines_by_pair[pair]:
                j = abs(x - y) + i
                p2, p3 = (j, x), (j, y)
                p0, p1 = (i, x), (i, y)
                squares.append((p0, p2, p3, p1))

    # assert len(squares) == len(set(squares))
    return len(squares)


def day3(text: str) -> dict[str, int]:
    test_1 = open("test_1", "r").read()
    return {"part1": part1(text), "part2": part2(text)}


if __name__ == "__main__":
    with open("input", "r") as fh:
        print(day3(fh.read()))
