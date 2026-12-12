class Node:
    def __init__(self, c: str):
        self.edges: "list[Node]" = []
        self.blocked: bool = c == '#'
        self.depth: int = 0
        self.visited: bool = False

class Graph:
    def __init__(self, data: list[str]):
        self.nodes: list[list[Node]] = [
            [Node(c) for c in row] for row in data
        ]
        self.origs: list[Node] = []
        self.dests: list[Node] = []
        for i,row in enumerate(data):
            for j,c in enumerate(row):
                node = self.nodes[i][j]
                if node.blocked: continue
                if c == '@': self.origs.append(node)
                if c == 'S': self.dests.append(node)
                if i: node.edges.append(self.nodes[i-1][j])
                if j: node.edges.append(self.nodes[i][j-1])
                if i<len(data)-1: node.edges.append(self.nodes[i+1][j])
                if j<len(row )-1: node.edges.append(self.nodes[i][j+1])

    def multi_bfs(self) -> int:
        return sum(self.bfs(start) for start in self.origs)

    def bfs(self, start: Node) -> int:
        queue = [start]
        while queue:
            node = queue.pop(0)
            if node in self.dests:
                self.dests.remove(node)
                return node.depth

            for neigh in node.edges:
                if neigh.blocked: continue
                if neigh.visited: continue
                neigh.depth = node.depth + 1
                neigh.visited = True
                queue.append(neigh)
        return float("inf")

def main(data: list[str]):
    graphs = [Graph(chunk.splitlines()) for chunk in data]
    prod_steps = 1
    for g in graphs:
        prod_steps *= g.multi_bfs()

    print(prod_steps) # PART 1: 48467607552
    print() # PART 2:

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip().split("\n\n")
    data = Path("input.txt").read_text().strip().split("\n\n")
    main(data)
