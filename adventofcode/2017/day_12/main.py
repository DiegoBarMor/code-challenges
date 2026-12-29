class Node:
    def __init__(self, name: int):
        self.name = name
        self.neighs: "set[Node]" = set()

    def connect(self, node: "Node"):
        self.neighs.add(node)
        node.neighs.add(self)

def rnds(start: Node) -> set[Node]:
    queue = {start}
    visited = set()
    while queue:
        node = queue.pop()
        if node in visited: continue
        visited.add(node)
        queue.update(node.neighs)
    return visited

def main(data: list[str]):
    nodes = [Node(i) for i in range(len(data))]
    for node,row in zip(nodes,data):
        neighs = (
            nodes[int(name.rstrip(','))]
            for name in row.split()[2:]
        )
        for neigh in neighs: node.connect(neigh)

    ungrouped = set(nodes)
    groups = []
    while ungrouped:
        start = ungrouped.pop()
        group = rnds(start)
        ungrouped -= group
        groups.append(group)

    group_0 = next(filter(lambda g: any(n.name == 0 for n in g), groups))

    print(len(group_0)) # PART 1: 141
    print(len(groups)) # PART 2: 171

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip().splitlines()
    data = Path("input.txt").read_text().strip().splitlines()
    main(data)
