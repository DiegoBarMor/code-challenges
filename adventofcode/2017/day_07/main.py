from collections import Counter

class Node:
    def __init__(self, name: str):
        self.name = name
        self.weight = 0
        self.parent: "None|Node" = None
        self.children: "list[Node]" = []

    def __hash__(self): return hash(self.name)

    def add_child(self, child: "Node") -> None:
        self.children.append(child)
        child.parent = self

def find_root(node: Node) -> Node:
    while node.parent is not None:
        node = node.parent
    return node

def find_bad_weight(leaves: list[Node]) -> int:
    visited: set[Node] = set()
    queue = leaves.copy()
    while queue:
        node = queue.pop(0)
        if node in visited: continue

        visited.add(node)
        p = node.parent
        if p is None: continue

        p.weight += node.weight
        queue.append(p)

        unique_wchildren = set(c.weight for c in node.children)
        if len(unique_wchildren) < 2: continue

        count_weights = Counter(c.weight for c in node.children).most_common()
        bad_weight = count_weights.pop()[0]
        ref_weight = count_weights.pop()[0]
        bad_child: Node = next(c for c in node.children if c.weight == bad_weight)
        return ref_weight - sum(c.weight for c in bad_child.children)

def main(data: list[str]):
    names = [row[:row.find(' ')] for row in data]
    nodes = {name: Node(name) for name in names}
    leaves: list[Node] = []
    for row in data:
        buffer = row.split()
        n0, weight = buffer[:2]
        node = nodes[n0]
        node.weight = int(weight.strip("()"))
        if len(buffer) == 2:
            leaves.append(node); continue

        for n1 in buffer[3:]:
            node.add_child(nodes[n1.rstrip(',')])

    print(find_root(leaves[0]).name) # PART 1: gmcrj
    print(find_bad_weight(leaves)) # PART 2: 391

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip().splitlines()
    data = Path("input.txt").read_text().strip().splitlines()
    main(data)
