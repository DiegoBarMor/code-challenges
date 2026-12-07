def parse_nids(line: str) -> list[tuple[int,int]]:
    id0,buffer = line.split('-')
    return [(int(id0),int(id1)) for id1 in buffer.split(',')]

class Node:
    def __init__(self, nid: int):
        self.nid: int = nid
        self.visited: bool = False
        self.edges: "list[Node]" = []

    def __repr__(self):
        return f"Node({self.nid}:{','.join(str(e.nid) for e in self.edges)})"

    def is_corner(self) -> bool:
        return len(self.edges) == 2

    def connect(self, node: "Node"):
        self.edges.append(node)
        node.edges.append(self)

    def disconnect(self, node: "Node"):
        self.edges.remove(node)
        node.edges.remove(self)

class Graph:
    def __init__(self, data: list[str]):
        self.nodes: dict[int, Node]
        self.all_layers: list[list[Node]] = [] # starting from outer layers and going deeper until the center (excluding the latter)
        self.load_data(data)

    def load_data(self, data: list[str]) -> None:
        nid_pairs = [tup for line in data for tup in parse_nids(line)]
        self.nodes = {
            nid: Node(nid) for nid in
            set(n0 for n0,_ in nid_pairs) | set(n1 for _,n1 in nid_pairs)
        }

        for id0,id1 in nid_pairs:
            self.nodes[id0].connect(self.nodes[id1])

    def find_corner(self) -> Node:
        for node in self.nodes.values():
            if node.is_corner(): return node
        raise RuntimeError()

    def find_borders(self) -> list[Node]:
        start: Node = self.find_corner()
        queue: list[Node] = [start]
        borders: list[Node] = []
        while queue:
            node = queue.pop()
            if node.visited: continue

            node.visited = True
            borders.append(node)
            for neigh in node.edges:
                if neigh.visited: continue
                if len(neigh.edges) > 3: continue
                queue.append(neigh)

        return borders

    def remove_nodes(self, nodes: list[Node]) -> None:
        for node in nodes:
            for neigh in node.edges.copy():
                neigh.disconnect(node)
            del self.nodes[node.nid]

    def trim_to_center(self) -> Node:
        while len(self.nodes) > 1:
            outer_layer = self.find_borders()
            self.all_layers.append(outer_layer.copy())
            self.remove_nodes(outer_layer)
        return next(iter(self.nodes.values()))

def main(data):
    g = Graph(data)
    center = g.trim_to_center()

    for layer in g.all_layers:
        nids = [n.nid for n in layer]
        print(len(nids), nids) # [WIP]

    print(center.nid) # PART 1: 1347
    print() # PART 2:

if __name__ == "__main__":
    with open("input.txt", 'r') as file:
    # with open("example.txt", 'r') as file:
        data = file.read().strip().split()
    main(data)
