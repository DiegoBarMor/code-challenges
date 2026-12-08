class Node:
    def __init__(self, name: str):
        self.name: str = name
        self.pos:   tuple[int, int] = None
        self.delta: tuple[int, int] = None
        self.child0: "Node" = None
        self.child1: "Node" = None
        self.tmp_instr: list[str] = []

    @classmethod
    def from_str(cls, data: str):
        buffer = data.split()
        name = buffer.pop(0)
        obj = cls(name)

        buffer.pop(0) # remove unnecessary "is"
        word = buffer.pop(0)

        if word == "at":
            x,y = buffer[0].split(',')
            obj.pos = (int(x), int(y))
            return obj

        if word == "between":
            obj.tmp_instr = buffer
            return obj

        _, from_name = buffer
        dx,dy = word.split(',')
        obj.delta = (int(dx), int(dy))
        obj.tmp_instr = [from_name]
        return obj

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
    def __init__(self, data: list[str]):
        nodes = map(Node.from_str, data)
        self.nodes: dict[str, Node] = {
            n.name : n for n in nodes
        }

        for node in self.nodes.values():
            if not node.tmp_instr: continue

            if len(node.tmp_instr) == 1:
                k0 = node.tmp_instr[0]
                node.child0 = self.nodes.get(k0)
                continue

            k0, _, k1 = node.tmp_instr
            node.child0 = self.nodes.get(k0)
            node.child1 = self.nodes.get(k1)

def main(data):
    g = Graph(data)
    shovel = g.nodes["SHOVEL"]
    pos_shovel = ','.join(map(str, shovel.retrieve_coords()))

    print(pos_shovel) # PART 1: 19154,14022
    print() # PART 2:

if __name__ == "__main__":
    with open("input.txt", 'r') as file:
    # with open("example.txt", 'r') as file:
        data = file.read().strip().splitlines()
    main(data)
