RIGHT = 0
DOWN = 1
LEFT = 2
UP = 3

RX1,RY1 = 47,30
RX2,RY2 = 29,59
RX3,RY3 = 56,35

def parse_nids(line: str) -> list[tuple[int,int]]:
    id0,buffer = line.split('-')
    return [(int(id0),int(id1)) for id1 in buffer.split(',')]

def rotate_layer(layer: list["Node"]) -> list["Node"]:
    nrot = len(layer) // 4
    return layer[nrot:] + layer[:nrot]

def flip_layer(layer: list["Node"]) -> list["Node"]:
    return [layer[0]] + layer[::-1][:-1]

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
        self.layer_names: list[list[str]] = [] # starting from outer layers and going deeper until the center (excluding the latter)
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
            self.layer_names.append([n.nid for n in outer_layer])
            self.remove_nodes(outer_layer)
        return next(iter(self.nodes.values()))

def main(data: list[str]):
    g = Graph(data)
    center = g.trim_to_center()
    layer_names = g.layer_names.copy()

    g = Graph(data)
    for depth in range(len(layer_names)-1):
        l0 = layer_names[depth]
        l1 = layer_names[depth+1]
        nodes_0 = [g.nodes[nid] for nid in l0]
        nodes_1 = [g.nodes[nid] for nid in l1]

        ### (1) 2
        ###  6 (7)
        for _ in range(4): # ensure the "starting" corners of each layer are in a same diagonal
            same_diag = any(nodes_1[0] in neigh.edges for neigh in nodes_0[0].edges)
            if same_diag: break
            nodes_1 = rotate_layer(nodes_1)

        ### 1 2 (3)
        ### 6 7 (8)
        same_direction = nodes_0[2] in nodes_1[1].edges
        if not same_direction:
            nodes_1 = flip_layer(nodes_1)

        layer_names[depth  ] = [n.nid for n in nodes_0]
        layer_names[depth+1] = [n.nid for n in nodes_1]

    ### assume origin (0,0) at top left corner
    ### assume most outer layer to define the direction of the coordinates
    x_1: int = None; y_1: int = None
    x_2: int = None; y_2: int = None
    x_3: int = None; y_3: int = None
    x_u: int = None; y_u: int = None
    for depth,names in enumerate(layer_names):
        nodes = [g.nodes[nid] for nid in names]
        layer_length = len(nodes) // 4

        x = depth; y = depth
        for i,node in enumerate(nodes):
            if node.nid == 1:    x_1, y_1 = x, y
            if node.nid == 2:    x_2, y_2 = x, y
            if node.nid == 3:    x_3, y_3 = x, y
            if node.nid == 2026: x_u, y_u = x, y

            direction = i // layer_length
            if   direction == RIGHT: x += 1
            elif direction == DOWN:  y += 1
            elif direction == LEFT:  x -= 1
            elif direction == UP:    y -= 1
            else: raise ValueError(f"Invalid direction: {direction}")

    import numpy as np
    ref_1 = np.array([RX1,RY1])
    ref_2 = np.array([RX2,RY2]) - ref_1
    ref_3 = np.array([RX3,RY3]) - ref_1

    pos_1 = np.array([x_1, y_1])
    pos_2 = np.array([x_2, y_2]) - pos_1
    pos_3 = np.array([x_3, y_3]) - pos_1
    pos_u = np.array([x_u, y_u]) - pos_1

    det = pos_2[0]*pos_3[1] - pos_2[1]*pos_3[0]
    matA = np.array([ref_2, ref_3])
    matB = (1/det) * np.array([
        [ pos_3[1], -pos_2[1]],
        [-pos_3[0],  pos_2[0]]
    ])
    mat = matA @ matB
    new_pos_u = (mat.T @ pos_u) + ref_1

    print(center.nid) # PART 1: 1347
    print(','.join(str(int(x)) for x in new_pos_u)) # PART 2: 33,41

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip().split()
    data = Path("input.txt").read_text().strip().split()
    main(data)
