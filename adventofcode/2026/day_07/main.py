import re

class Node:
    def __init__(self, name: str):
        self.name: str = name
        self.pos:   tuple[int, int] = None
        self.delta: tuple[int, int] = None
        self.child0: "Node" = None
        self.child1: "Node" = None

    def parse_str(self, data: str, all_nodes: dict[str, "Node"]):
        buffer = data.split()
        buffer = buffer[2:] # remove [name,"is"]
        word = buffer.pop(0)

        if word == "at":
            x,y = buffer[0].split(',')
            self.pos = (int(x), int(y))
        elif word == "between":
            k0, _, k1 = buffer
            self.child0 = all_nodes[k0]
            self.child1 = all_nodes[k1]
        else:
            _, k0 = buffer
            dx,dy = word.split(',')
            self.delta = (int(dx), int(dy))
            self.child0 = all_nodes[k0]

    def retrieve_coords(self) -> tuple[int,int]:
        if self.pos is not None: return self.pos

        if (self.delta is not None) and (self.child0 is not None):
            refx,refy = self.child0.retrieve_coords()
            dx,dy = self.delta
            self.pos = (refx + dx, refy + dy)
            return self.pos

        if (self.child0 is not None) and (self.child1 is not None):
            r0x,r0y = self.child0.retrieve_coords()
            r1x,r1y = self.child1.retrieve_coords()
            self.pos = ((r0x+r1x)//2, (r0y+r1y)//2)
            return self.pos

        raise RuntimeError()

class Graph:
    def __init__(self, data: str):
        names = set(re.findall(r"[A-Z]+", data, re.MULTILINE))
        self.nodes: dict[str, Node] = {
            name : Node(name) for name in names
        }
        for line in data.splitlines():
            name = line[:line.find(' ')]
            self.nodes[name].parse_str(line, self.nodes)

def main(data: str):
    g = Graph(data)
    shovel = g.nodes["SHOVEL"]
    pos_shovel = ','.join(map(str, shovel.retrieve_coords()))

    # xmark = g.nodes["X"]
    # pos_xmark = ','.join(map(str, xmark.retrieve_coords()))

    print(pos_shovel) # PART 1: 19154,14022
    # print(pos_xmark) # PART 2:

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip()
    data = Path("input.txt").read_text().strip()
    main(data)
