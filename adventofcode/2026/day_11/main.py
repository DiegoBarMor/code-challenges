def clean_instruction(instr: str):
    idx = instr.find("if")
    return instr if idx == -1 else f"{instr[idx:]}: {instr[:idx]}"

def main(data: list[str]):
    out = {"acc": 2026}
    for instr in map(clean_instruction, data):
        exec(instr, globals = out)

    print(out["acc"]) # PART 1: 146879098
    print() # PART 2:

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip().splitlines()
    data = Path("input.txt").read_text().strip().splitlines()
    main(data)
