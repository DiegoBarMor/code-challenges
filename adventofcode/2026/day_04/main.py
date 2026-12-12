def is_equivalent_substr(s0: str, s1: str) -> bool:
    return all((c0==c1) or (c0=='?') or (c1=='?') for c0,c1 in zip(s0,s1))

def is_valid_length(line: str, n: int) -> bool:
    l = len(line)
    buffer = line + '?'*(n - l%n)
    chunks = [buffer[i*n:(i+1)*n] for i in range(len(buffer) // n)]
    unique_chunks = list(set(chunks))
    if len(unique_chunks) == 1: return True

    for i,s0 in enumerate(unique_chunks[:-1]):
        for s1 in unique_chunks[i+1:]:
            if not is_equivalent_substr(s0,s1): return False
    return True

def calc_min_instructions(line: str) -> int:
    for l in range(1, len(line)):
        if is_valid_length(line, l): return l
    return len(line)

def main(data: list[str]):
    total_sep = sum(map(calc_min_instructions, data))
    total_merged = sum(map(calc_min_instructions, [''.join(data)]))

    print(total_sep) # PART 1: 8066
    print(total_merged) # PART 2: 1959

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip().split()
    data = Path("input.txt").read_text().strip().split()
    main(data)
