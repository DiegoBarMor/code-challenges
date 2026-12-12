import re

class Marker:
    def __init__(self, re_match: re.Match):
        self.i, self.j = re_match.span()
        self.subsequent, self.repeat = map(int,
            re_match.group().lstrip('(').rstrip(')').split('x')
        )

    def __len__(self): return self.j - self.i

def get_markers(chars: str):
    return (Marker(m) for m in re.finditer(r"\(\d+x\d+\)", chars))

def decompress_v1(chars: str) -> int:
    current_pos = 0
    lenexpanded = len(chars)
    for m in get_markers(chars):
        if m.i < current_pos: continue
        current_pos = m.j + m.subsequent
        lenexpanded += m.subsequent*(m.repeat-1) - len(m)
    return lenexpanded

def decompress_v2(chars: str) -> int:
    reps = [1 for _ in chars]
    for m in get_markers(chars):
        for i in range(m.j, m.j+m.subsequent):
            reps[i] *= m.repeat
        for i in range(m.i, m.j):
            reps[i] = 0
    return sum(reps)

def main(data: str):
    print(decompress_v1(data)) # PART 1: 183269
    print(decompress_v2(data)) # PART 2: 11317278863

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip().replace(' ', '').replace('\n', '')
    data = Path("input.txt").read_text().strip().replace(' ', '').replace('\n', '')
    main(data)
