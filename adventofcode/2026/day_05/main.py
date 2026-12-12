MAX_VAL_LEN = 4

def op_num(val: str, change: str) -> str:
    return f"{val}{change}" if val != '0' else change

def op_mul(val: str, change: str) -> str:
    return str(int(val) * int(change))

def op_div(val: str, change: str) -> str:
    return str(int(val) // int(change))

def op_rpl(val: str, old: str, new: str) -> str:
    return val.replace(old, new)

def op_oct(val: str) -> str:
    return f"{int(val):o}"

def op_del(val: str) -> str:
    return val[:-1] if len(val) > 1 else '0'

def parse_instr(instr: str) -> tuple[callable,list]:
    buffer = instr[1:-1]
    if buffer == "oct":  return (op_oct,[])
    if buffer == "bksp": return (op_del,[])
    if buffer[0] == '*': return (op_mul,[buffer[1:]])
    if buffer[0] == '/': return (op_div,[buffer[1:]])
    if "->" in buffer:   return (op_rpl,buffer.split("->"))
    return op_num,buffer

def apply_combos(instrs, max_ncombo: int) -> set[str]:
    queue: set[tuple[str,int]] = {('0',0)}
    out: set[str] = set()
    while queue:
        start,depth = queue.pop()
        out.add(start)
        if depth == max_ncombo: continue

        for instr,args in instrs:
            val: str = instr(start, *args)
            if len(val) > MAX_VAL_LEN: continue
            if val in out: continue
            out.add(val)
            queue.add((val,depth+1))
    return out

def main(data: list[str]):
    instrs = [parse_instr(x) for x in data]
    nums_max3    = sum(map(int, apply_combos(instrs, 3)))
    nums_unbound = sum(map(int, apply_combos(instrs, float("inf"))))

    print(nums_max3) # PART 1: 20946
    print(nums_unbound) # PART 2: 38466243

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip().split()
    data = Path("input.txt").read_text().strip().split()
    main(data)
