def update_v1(delta: int) -> int:
    return delta + 1

def update_v2(delta: int) -> int:
    return delta + (1 if delta < 3 else -1)

def run_loop(data: list[str], updater: callable) -> int: 
    deltas = list(map(int, data))
    pointer = 0
    steps = 0
    while 0 <= pointer < len(deltas):
        steps += 1
        d = deltas[pointer] 
        deltas[pointer] = updater(d)
        pointer += d
    return steps

def main(data: list[str]):
    print(run_loop(data, update_v1)) # PART 1: 325922
    print(run_loop(data, update_v2)) # PART 2: 24490906

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip().split()
    data = Path("input.txt").read_text().strip().split()
    main(data)
