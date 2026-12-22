def add_one(idx: int, i0: int, i1: int) -> int:
    if i1 == i0: return 0
    if i1 > i0: return int(i0 < idx <= i1)
    return int(idx <= i1 or i0 < idx)

def main(data: list[str]):
    state: tuple[int] = tuple(map(int, data))
    visited: dict[tuple[int], int] = {}
    while state not in visited:
        visited[state] = len(visited)
        i0,maxb = max(enumerate(state), key = lambda t: t[1])
        base_addition = maxb // len(state)
        i1 = i0 + maxb % len(state)
        if i1 > len(state)-1: i1 -= len(state)
        state = tuple(
            (b if idx != i0 else 0) + base_addition + add_one(idx, i0, i1)
            for idx,b in enumerate(state)
        )

    print(len(visited)) # PART 1: 7864
    print(len(visited) - visited[state]) # PART 2: 1695

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip().split()
    data = Path("input.txt").read_text().strip().split()
    main(data)
