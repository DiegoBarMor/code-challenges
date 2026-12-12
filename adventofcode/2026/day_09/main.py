from enum import Enum, auto

class Kind(Enum):
    OBSTRUCT = auto()
    DAMAGED = auto()
    VERTICAL = auto()
    HORIZONTAL = auto()
    DOWN_RIGHT = auto()
    DOWN_LEFT = auto()
    UP_RIGHT = auto()
    UP_LEFT = auto()

    @classmethod
    def parse(cls, char: str):
        match char:
            case '#': return cls.OBSTRUCT
            case '.': return cls.DAMAGED
            case '|': return cls.VERTICAL
            case '-': return cls.HORIZONTAL
            case 'F': return cls.DOWN_RIGHT
            case '7': return cls.DOWN_LEFT
            case 'L': return cls.UP_RIGHT
            case 'J': return cls.UP_LEFT
            case _: raise ValueError()

    def __str__(self):
        match self:
            case self.OBSTRUCT: return '▓'
            case self.DAMAGED: return '·'
            case self.VERTICAL: return '│'
            case self.HORIZONTAL: return '─'
            case self.DOWN_RIGHT: return '╭'
            case self.DOWN_LEFT: return '╮'
            case self.UP_RIGHT: return '╰'
            case self.UP_LEFT: return '╯'

    def cost(self):
        match self:
            case self.OBSTRUCT: return 0
            case self.DAMAGED: return 0
            case self.VERTICAL: return 2
            case self.HORIZONTAL: return 3
            case self.DOWN_RIGHT: return 5
            case self.DOWN_LEFT: return 7
            case self.UP_RIGHT: return 11
            case self.UP_LEFT: return 13

class Node:
    def __init__(self, kind: str, x: int, y: int):
        self.x = x
        self.y = y
        self.kind = Kind.parse(kind)
        self.west  : Node = None
        self.north : Node = None
        self.east  : Node = None
        self.south : Node = None

    def is_damaged(self)  -> bool: return self.kind == Kind.DAMAGED
    def allows_N(self) -> bool: return self.kind in (Kind.VERTICAL, Kind.DOWN_LEFT, Kind.DOWN_RIGHT)
    def allows_E(self) -> bool: return self.kind in (Kind.HORIZONTAL, Kind.DOWN_LEFT, Kind.UP_LEFT)
    def allows_S(self) -> bool: return self.kind in (Kind.VERTICAL, Kind.UP_LEFT, Kind.UP_RIGHT)
    def allows_W(self) -> bool: return self.kind in (Kind.HORIZONTAL, Kind.DOWN_RIGHT, Kind.UP_RIGHT)

    def resolve_NW(self) -> bool:
        if self.north.is_damaged() or self.west.is_damaged(): return False
        allowed_n = self.north.allows_N() #  │   ▓   │   ▓
        allowed_w = self.west.allows_W()  # ▓?  ─?  ─╯  ▓╭
        if allowed_n ^ allowed_w: return False
        self.kind = Kind.UP_LEFT if allowed_n else Kind.DOWN_RIGHT
        return True

    def resolve_NE(self) -> bool:
        if self.north.is_damaged() or self.east.is_damaged(): return False
        allowed_n = self.north.allows_N() # │   ▓   │   ▓
        allowed_e = self.east.allows_E()  # ?▓  ?─  ╰─  ╮▓
        if allowed_n ^ allowed_e: return False
        self.kind = Kind.UP_RIGHT if allowed_n else Kind.DOWN_LEFT
        return True

    def resolve_SE(self) -> bool:
        if self.south.is_damaged() or self.east.is_damaged(): return False
        allowed_s = self.south.allows_S() # ?▓  ?─  ╭─  ╯▓
        allowed_e = self.east.allows_E()  # │   ▓   │   ▓
        if allowed_s ^ allowed_e: return False
        self.kind = Kind.DOWN_RIGHT if allowed_s else Kind.UP_LEFT
        return True

    def resolve_SW(self) -> bool:
        if self.south.is_damaged() or self.west.is_damaged(): return False
        allowed_s = self.south.allows_S() # ▓   ─?  ─╮  ▓╰
        allowed_w = self.west.allows_W()  # ?│   ▓   │   ▓
        if allowed_s ^ allowed_w: return False
        self.kind = Kind.DOWN_LEFT if allowed_s else Kind.UP_RIGHT
        return True

    def resolve_NS(self) -> bool:
        if self.north.is_damaged() or self.south.is_damaged(): return False
        allowed_n = self.north.allows_N()
        allowed_s = self.south.allows_S()
        ### ▓   │   │    │    ▓    ▓
        ### ─   │   ╯▓   ╰─   ╮▓   ╭─
        ### ▓   │   ▓    ▓    │    │
        if not (allowed_n ^ allowed_s):
            self.kind = Kind.VERTICAL if allowed_n else Kind.HORIZONTAL
            return True

        if not self.east.is_damaged():
            allowed_e = self.east.allows_E()
            self.kind = (Kind.UP_RIGHT if allowed_e else Kind.UP_LEFT) \
                if allowed_n else (Kind.DOWN_RIGHT if allowed_e else Kind.DOWN_LEFT)
            return True
        return False

    def resolve_WE(self) -> bool:
        if self.west.is_damaged() or self.east.is_damaged(): return False
        allowed_w = self.west.allows_W()
        allowed_e = self.east.allows_E()
        ###              ▓     │     ▓     │
        ### ▓│▓   ───   ─╮▓   ─╯▓   ▓╭─   ▓╰─
        if not (allowed_w ^ allowed_e):
            self.kind = Kind.HORIZONTAL if allowed_w else Kind.VERTICAL
            return True

        if not self.north.is_damaged():
            allowed_n = self.north.allows_N()
            self.kind = (Kind.UP_LEFT if allowed_n else Kind.DOWN_LEFT) \
                if allowed_w else (Kind.UP_RIGHT if allowed_n else Kind.DOWN_RIGHT)
            return True
        return False

    def cost(self) -> int:
        return (1000*self.x + self.y + 1) * self.kind.cost()

NODE_OUTSIDE = Node('#',-1,-1)

class Grid:
    def __init__(self, data: list[str]):
        self.nodes: list[list[Node]] = [
            [Node(c,x,y) for x,c in enumerate(line)]
            for y,line in enumerate(data)
        ]
        self.xsize = len(self.nodes[0])
        self.ysize = len(self.nodes)
        self.damaged: list[Node] = []

        for i, row in enumerate(self.nodes):
            for j,node in enumerate(row):
                node.north = self.nodes[i-1][j] if i else NODE_OUTSIDE
                node.south = self.nodes[i+1][j] if i<len(self.nodes)-1 else NODE_OUTSIDE
                node.west  = self.nodes[i][j-1] if j else NODE_OUTSIDE
                node.east  = self.nodes[i][j+1] if j<len(row)-1 else NODE_OUTSIDE
                if node.kind != Kind.DAMAGED: continue
                self.damaged.append(node)

    def __repr__(self):
        return "GRID:\n"+'\n'.join(
            ''.join(str(node.kind) for node in row)
            for row in self.nodes
        )

    def repair(self) -> None:
        n_damaged: int = -1
        while n_damaged != len(self.damaged):
            n_damaged = len(self.damaged)
            still_damaged: list = []
            # print(self)
            # print(len(self.damaged))
            while self.damaged:
                node = self.damaged.pop(-1)
                if any((
                    node.resolve_NW(),
                    node.resolve_NE(),
                    node.resolve_SE(),
                    node.resolve_SW(),
                    node.resolve_NS(),
                    node.resolve_WE(),
                )): continue
                still_damaged.append(node)
            self.damaged = still_damaged
            # print(len(self.damaged))

    def cost(self) -> int:
        return sum(node.cost() for row in self.nodes for node in row)

def main(data: list[str]):
    g = Grid(data)
    g.repair()
    print(g.cost()) # PART 1: 8008943636
    print() # PART 2:

if __name__ == "__main__":
    from pathlib import Path
    # data = Path("example.txt").read_text().strip().split()
    data = Path("input.txt").read_text().strip().split()
    main(data)
