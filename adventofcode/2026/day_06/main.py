def parse_nids(line: str) -> list[tuple[int,int]]:
    id0,buffer = line.split('-')
    return [(int(id0),int(id1)) for id1 in buffer.split(',')]

class Node:
    def __init__(self, nid: int):
        self.nid: int = nid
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
        nid_pairs = [tup for line in data for tup in parse_nids(line)]
        self.nodes: dict[int, Node] = {
            nid: Node(nid) for nid in
            set(n0 for n0,_ in nid_pairs) | set(n1 for _,n1 in nid_pairs)
        }

        for id0,id1 in nid_pairs:
            self.nodes[id0].connect(self.nodes[id1])

    def find_corner(self) -> Node:
        for node in self.nodes.values():
            if node.is_corner(): return node
        raise RuntimeError()

    def trim_borders(self) -> None:
        start: Node = self.find_corner()
        queue: set[Node] = {start}
        visited: set[Node] = set()
        borders: set[Node] = {start}
        while queue:
            node = queue.pop()
            visited.add(node)
            for neigh in node.edges:
                if neigh in visited: continue
                if len(neigh.edges) > 3: continue
                borders.add(neigh)
                queue.add(neigh)

        for node in borders:
            for neigh in node.edges.copy():
                neigh.disconnect(node)
            del self.nodes[node.nid]

    def trim_to_center(self) -> Node:
        while len(self.nodes) > 1:
            self.trim_borders()
        return tuple(self.nodes.values())[0]

def main(data):
    g = Graph(data)
    center = g.trim_to_center()

    print(center.nid) # PART 1: 1347
    print() # PART 2:

if __name__ == "__main__":
    with open("input.txt", 'r') as file:
    # with open("example.txt", 'r') as file:
        data = file.read().strip().split()
    main(data)
