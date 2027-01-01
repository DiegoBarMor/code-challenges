import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from day_10.main import init_ring, init_lenghts, knot_hash

SIZE = 128

class Node:
    def __init__(self, relevant: bool):
        self.relevant = relevant
        self.neighs: "list[Node]" = []
        self.visited: bool = False

def rnds(start: Node) -> set[Node]:
    queue = {start}
    traversed: set[Node] = set()
    while queue:
        node = queue.pop()
        if node.visited: continue
        node.visited = True
        traversed.add(node)

        if not node.relevant: continue
        queue.update(node.neighs)
    return traversed

def segment_regions(nodes: list[Node]):
    ungrouped = set(nodes)
    nregions = 0
    while ungrouped:
        node = ungrouped.pop()
        if not node.relevant: continue
        ungrouped -= rnds(node)
        nregions += 1
    return nregions

def hex2bin(hex: str) -> str:
    return ''.join(f"{int(c,16):04b}" for c in hex)

def main(data: list[str]):
    ring = init_ring()
    hashes = (
        hex2bin(knot_hash(ring, init_lenghts(f"{data}-{i}"))) for i in range(SIZE)
    )
    nodes = [Node(c == "1") for row in hashes for c in row]
    for idx,node in enumerate(nodes):
        y = idx // SIZE
        x = idx %  SIZE
        if x: node.neighs.append(nodes[idx-1])
        if x < SIZE-1: node.neighs.append(nodes[idx+1])
        if y: node.neighs.append(nodes[idx-SIZE])
        if y < SIZE-1: node.neighs.append(nodes[idx+SIZE])

    print(sum(n.relevant for n in nodes)) # PART 1: 8074
    print(segment_regions(nodes)) # PART 2: 1212

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip()
    data = Path("input.txt").read_text().strip()
    main(data)
