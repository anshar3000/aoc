map = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def calc_offset(current, next):
    offset = (next - current) % len(map)
    return len(map) if offset == 0 else offset


def part1(txt: str) -> int:
    count = 0
    current = "r"
    for code in txt:
        current_code_num = map[current]
        code_num = map[code]
        offset = calc_offset(current_code_num, code_num)
        count += offset
        current = code
    return count


def part2(txt: str) -> int:
    current = "r"
    rearragement = ""
    remaining = txt

    while True:
        rearragement += "".join(current for i in range(remaining.count(current)))
        remaining = "".join("" if x == current else x for x in remaining)

        if remaining == "":
            break

        current = sorted(
            [(x, calc_offset(map[current], map[x])) for x in set(remaining)],
            key=lambda x: -x[1],
        )[0][0]

    return part1(rearragement)


def day2(txt: str):
    assert part1("roygbv") == 11
    assert part2("groovyyoyo") == 55
    return {"part1": part1(txt), "part2": part2(txt)}


if __name__ == "__main__":
    with open("input", "r") as fh:
        print(day2(fh.read()[:-1]))
