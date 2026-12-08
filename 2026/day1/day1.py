from functools import reduce


def day1(txt: str):
    ns = [int(x) for x in txt.split()]
    map = {}
    for n in ns:
        map.setdefault(n, 0)
        map[n] += 1
    top_three = [x[0] for x in sorted(map.items(), key=lambda x: -x[1])[:3]]
    bottom_three = [x[0] for x in sorted(map.items(), key=lambda x: x[1])[:3]]
    return {
        "part1": int(reduce(lambda x, y: x * y, top_three)),
        "part2": int(reduce(lambda x, y: x * y, bottom_three)),
    }


if __name__ == "__main__":
    with open("input", "r") as fh:
        print(day1(fh.read()))
