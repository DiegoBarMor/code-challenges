SEQ = "roygbv"
CHAR2NUM: dict[str, int] = {k:i for i,k in enumerate(SEQ)}
PRIORITY: dict[str, int] = {k:i for i,k in enumerate(SEQ[0] + SEQ[1:][::-1])}

def maximize_steps(s: str) -> str:
    return ''.join(sorted(s,
        key = lambda c: PRIORITY[c]
    ))

def nsteps(i: str, j: str) -> int:
    if i == j: return len(CHAR2NUM)
    return (CHAR2NUM[j] - CHAR2NUM[i]) % len(CHAR2NUM)

def count_total_steps(s: str) -> int:
    return sum(nsteps(i,j) for i,j in zip(s[:-1], s[1:]))

def main(data: str):
    data = 'r' + data # always start at an implicit r
    total_steps = count_total_steps(data)
    max_total_steps = count_total_steps(maximize_steps(data))

    print(total_steps) # PART 1: 3937
    print(max_total_steps) # PART 2: 6397

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip()
    data = Path("input.txt").read_text().strip()
    main(data)
