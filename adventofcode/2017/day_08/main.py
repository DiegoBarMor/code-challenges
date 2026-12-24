def parse_instr(instr: list[str]) -> str:
    instr[1] = "+=" if instr[1] == "inc" else "-="
    return ' '.join(instr) + " else 0"

def main(data: list[str]):
    rows = [row.split() for row in data]
    regvals = {r[0]:0 for r in rows}
    maxreg = 0
    for row in rows:
        instr = parse_instr(row)
        exec(instr, globals = regvals)
        maxreg = max(maxreg, regvals[row[0]])
    del regvals["__builtins__"]

    print(max(regvals.values())) # PART 1: 6343
    print(maxreg) # PART 2: 7184

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip().splitlines()
    data = Path("input.txt").read_text().strip().splitlines()
    main(data)
