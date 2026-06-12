class Node(object):
    def __init__(self, coords, weight):
        self.children = []
        self.coords = coords
        self.i, self.j = coords
        self.weight = weight


def view(l):
    for row in l:
        print([("") if cell is None else cell.weight for cell in row])

"""   1
    0   2
      3
"""

def solution(map):
    h = len(map)
    w = len(map[0])

    if h == 2 and w == 2: return 3

    virtual_inf = h * w + 1
    min_path = h + w - 1


    alternative_routes = [  [[None if cell else Node((i,j), virtual_inf * 3) for j,cell in enumerate(row)] for i,row in enumerate(map)]  ]




    route = alternative_routes.pop()

    view(route)
    print("++++++++++")

    start = route[0][0]
    start.weight = min_path

    stack = [start]

    while stack:
        current_node = stack.pop()

        i,j = current_node.coords

        children = [bool(j),    bool(i),    j < (w - 1),    i < (h - 1)]


        for dir,child in enumerate(children):
            if child:
                child_i, child_j = [
                (i, j - 1),
                (i - 1, j),
                (i, j + 1),
                (i + 1, j)
                ][dir]


                cell = route[child_i][child_j]
                if cell is None:
                    continue
                if cell.dir_origin == dir:
                    continue

                current_node.children.append(cell)


                if cell.weight == virtual_inf * 3:
                    cell.weight = current_node.weight + 1
                    # cell.dir_origin = [2, 3, 0, 1][dir]
                    cell.dir_origin = (dir + 2) % 4


                    stack.append(cell)


                elif current_node.weight + 1 < cell.weight:
                    internal_stack = [cell]
                    while internal_stack:
                        internal_current = internal_stack.pop()
                        for internal_child in internal_current.children:

                            internal_child.weight += 1
                            internal_stack.append(internal_child)


                    pass


        # current_node.children.sort(key = lambda x: x.weight)
        # stack.sort(key = lambda x: x.weight)
        # print("Stack:", [n.coords for n in stack])
        # print("------- END LOOP -------")

    # print(route[0][1].dir_origin)


    view(route)

    print("!!!!!!")
    for row in route:
        print(["" if cell is None else [c.coords for c in cell.children] for cell in row])
    print("!!!!!!")



    return route[-1][-1].weight


# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
import time
def test(inpt, n):
    start = time.time()
    output = solution(inpt)
    print(f">>> Test {n} output: {output}, in {time.time() - start} seconds")

# test([[0, 0, 0, 0, 0, 0],
#       [1, 1, 1, 1, 1, 0],
#       [0, 0, 0, 0, 0, 0],
#       [0, 1, 1, 1, 1, 1],
#       [0, 1, 1, 1, 1, 1],
#       [0, 0, 0, 0, 0, 0]], 0)

# test([[0, 0, 0, 0, 0, 0],
#       [0, 1, 1, 1, 1, 0],
#       [0, 0, 0, 0, 0, 0],
#       [0, 1, 1, 1, 1, 1],
#       [0, 1, 1, 1, 1, 1],
#       [0, 0, 0, 0, 0, 0]], 1)

test([[0, 1, 0, 0, 0, 0, 1],
      [0, 1, 1, 1, 1, 0, 1],
      [0, 0, 0, 0, 0, 0, 1],
      [0, 1, 1, 1, 0, 1, 1],
      [0, 1, 0, 0, 0, 1, 1],
      [0, 1, 0, 1, 0, 1, 1],
      [0, 0, 0, 1, 0, 0, 0]], 2)


"""
Prepare the Bunnies' Escape
===========================

You're awfully close to destroying the LAMBCHOP doomsday device and freeing Commander Lambda's bunny workers, but once they're free of the work duties the bunnies are going to need to escape Lambda's space station via the escape pods as quickly as possible. Unfortunately, the halls of the space station are a maze of corridors and dead ends that will be a deathtrap for the escaping bunnies. Fortunately, Commander Lambda has put you in charge of a remodeling project that will give you the opportunity to make things a little easier for the bunnies. Unfortunately (again), you can't just remove all obstacles between the bunnies and the escape pods - at most you can remove one wall per escape pod path, both to maintain structural integrity of the station and to avoid arousing Commander Lambda's suspicions.

You have maps of parts of the space station, each starting at a work area exit and ending at the door to an escape pod. The map is represented as a matrix of 0s and 1s, where 0s are passable space and 1s are impassable walls. The door out of the station is at the top left (0,0) and the door into an escape pod is at the bottom right (w-1,h-1).

Write a function solution(map) that generates the length of the shortest path from the station door to the escape pod, where you are allowed to remove one wall as part of your remodeling plans. The path length is the total number of nodes you pass through, counting both the entrance and exit nodes. The starting and ending positions are always passable (0). The map will always be solvable, though you may or may not need to remove a wall. The height and width of the map can be from 2 to 20. Moves can only be made in cardinal directions; no diagonal moves are allowed.
"""

"""
-- Python cases --
Input:
solution.solution([[0, 1, 1, 0], [0, 0, 0, 1], [1, 1, 0, 0], [1, 1, 1, 0]])
Output:
    7

Input:
solution.solution([[0, 0, 0, 0, 0, 0], [1, 1, 1, 1, 1, 0], [0, 0, 0, 0, 0, 0], [0, 1, 1, 1, 1, 1], [0, 1, 1, 1, 1, 1], [0, 0, 0, 0, 0, 0]])
Output:
    11
"""
