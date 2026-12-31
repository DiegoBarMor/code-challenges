class Layer:
    def __init__(self, depth: int, cover: int = 0):
        self.depth: int = depth
        self.cover: int = cover

    def is_caught(self, offset: int) -> bool:
        d = self.depth + offset
        top_every = (self.cover-1)*2
        return not (d % top_every)

    def calc_severity(self, offset: int) -> int:
        d = self.depth + offset
        return self.is_caught(offset) * d * self.cover

def total_severity(layers: list[Layer], offset: int = 0) -> int:
    return sum(l.calc_severity(offset) for l in layers)

def find_uncaught(layers: list[Layer]) -> int:
    offset = -1
    caught = True
    while caught:
        offset += 1
        caught = any(l.is_caught(offset) for l in layers)
    return offset

def main(data: list[str]):
    vals = (map(int, row.split(": ")) for row in data)
    layers = [Layer(d,c) for d,c in vals]

    print(total_severity(layers)) # PART 1: 3184
    print(find_uncaught(layers)) # PART 2: 3878062

if __name__ == "__main__":
    from pathlib import Path
    data = Path("example.txt").read_text().strip().splitlines()
    data = Path("input.txt").read_text().strip().splitlines()
    main(data)
