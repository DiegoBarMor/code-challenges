MAX_NCOMBO = 3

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

def apply_combos(instrs, n: int, start: str) -> set[str]:
    out: set[str] = set()

    for instr,args in instrs:
        if n == MAX_NCOMBO: continue
        val: str = instr(start, *args)
        out.add(val)
        out.update(apply_combos(instrs, n+1, val))

    return out

def main(data):
    instrs = [parse_instr(x) for x in data]
    nums = set(int(n) for n in apply_combos(instrs, 0, '0'))

    print(sum(nums)) # PART 1: 20946
    print() # PART 2:

if __name__ == "__main__":
    with open("input.txt", 'r') as file:
    # with open("example.txt", 'r') as file:
        data = file.read().strip().split()
    main(data)
