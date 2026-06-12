def solution(map):
    def neighbours(i, j, route): # gives the adjacent cells of a node in a given route map
        neighs = []
        if j < (w - 1): neighs.append((i, j + 1)) # Priority of direction of movement:
        if i < (h - 1): neighs.append((i + 1, j)) #   3   > right and down movements are prioritized
        if j:           neighs.append((i, j - 1)) # 2   0 > beacuase they tend more directly towards the
        if i:           neighs.append((i - 1, j)) #   1   > end node (bottom-right cell)
        return [route[i_][j_] for i_,j_ in neighs]

    ########## PART I: Prepare basic parameters
    h = len(map)    # height, number of rows. <i> iterates between 0 and h - 1
    w = len(map[0]) # width,  number of cols. <j> iterates between 0 and w - 1

    if (h == 2) and (w == 2): return 3 # basic scenario

    virtual_inf  = h * w + 1   # virtual infinity, value exceding any possible path weights
    shortestPath = h + w - 1   # shortest path possible between start and finish
    min_path     = virtual_inf # <min_path> stores the less weighted path found until now

    ########## PART II: Buid basic route map and find breakable walls
    base_map, walls = [], []             # constructs the base map, asigning nodes with virtual_inf weight and isWall tags
    for i,row in enumerate(map):         # (if cell == 1, mark the node as a wall (isWall = True) and add it to the list of walls)
        base_map.append([])
        for j,cell in enumerate(row):    # "weight" is amount of nodes traversed to reach this cell (including the cell itself)
            base_map[-1].append({"coords" : (i,j), "weight" : virtual_inf, "isWall" : bool(cell)})
            if cell: walls.append((i,j)) # store coords (i,j) of the wall

    base_map[0][0]["weight"] = 1   # start node has weight of 1

    breakable_walls = [None]       # list all useful walls to be broken. Start with a None for the case of not breaking any wall
    for i,j in walls:              # consider only the walls with at least two adjacent "hallway" (isWall = False) cells
        adj_hallway_counter = 0
        for neigh in neighbours(i, j, base_map):
            if not neigh["isWall"]: adj_hallway_counter += 1
        if adj_hallway_counter >= 2:
            breakable_walls.append((i,j))

    ########## PART III: Perform a Breadth First Search (BFS) for each possible wall-breaking
    for wall_to_break in breakable_walls:
        route = [[c.copy() for c in row] for row in base_map] # current route is a deep copy of the original base_map
        stack = [route[0][0]]                                 # initializes graph traversal stack with the start node

        if wall_to_break: # breaks the current wall, except for the first element <None>, which is the test case without breaking any wall
            wall_i, wall_j = wall_to_break
            route[wall_i][wall_j]["isWall"] = False

        while stack: # graph traversal
            current_node = stack.pop(0) # pops first element to perform a BFS, last element would be for a DFS
            new_weight =   current_node["weight"] + 1
            i, j =         current_node["coords"]

            if new_weight == min_path: break      # stop examining this alternative route if the min_path is reached
            for cell in neighbours(i, j, route):  # check the adjacent cells of a node
                if cell["isWall"]: continue              # ignore walls
                if cell["weight"] == virtual_inf:        # consider only cells that haven't been visited before
                    if cell["coords"] == (h - 1, w - 1): # stop examining if end node is reached
                        min_path = new_weight
                        stack *= 0; break   # --- stack *= 0 is equivalent to stack.clear (compatibility with python 2) ---
                    cell["weight"] = new_weight          # update node and feed the stack to continue the BFS
                    stack.append(cell)

        if min_path == shortestPath: break        # if there's a path with the shortest possible weight, stop checking altogether
    return min_path


# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
import time
def view(l):
    for row in l:
        print([("") if cell.isWall else cell.weight for cell in row])
    print("++++++++++")

"""   3
    2   0
      1
"""
def test(inpt, n):
    start = time.time()
    output = solution(inpt)
    print(f">>> Test {n} output: {output}, in {time.time() - start} seconds")

test([[0, 1, 1, 0], [0, 0, 0, 1], [1, 1, 0, 0], [1, 1, 1, 0]], 0)
test([[0, 0, 0, 0, 0, 0], [1, 1, 1, 1, 1, 0], [0, 0, 0, 0, 0, 0], [0, 1, 1, 1, 1, 1], [0, 1, 1, 1, 1, 1], [0, 0, 0, 0, 0, 0]], 1)


test([
[0,1,1,1,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1],
[0,0,0,1,0,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1],
[0,1,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1],
[0,1,1,1,1,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1],
[0,1,1,0,1,1,0,0,1,1,1,1,1,1,1,1,1,1,1,1],
[0,1,1,0,0,0,1,0,1,1,1,1,1,1,1,1,1,1,1,1],
[0,1,1,1,1,1,0,1,0,1,1,1,1,1,1,1,1,1,1,1],
[0,1,1,1,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1,1],
[0,1,1,1,1,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1],
[0,1,1,1,0,1,1,1,1,0,1,1,1,1,1,1,1,1,1,1],
[0,1,1,1,0,0,0,0,0,0,1,0,0,0,1,1,1,1,1,1],
[0,1,1,1,0,1,1,1,1,0,1,0,1,1,1,1,1,1,1,1],
[0,1,1,1,0,1,1,1,0,1,1,0,0,0,1,1,1,1,1,1],
[0,1,0,0,0,1,1,1,0,1,1,0,1,1,1,1,1,1,1,1],
[0,1,0,1,1,1,1,1,0,0,0,0,1,1,1,1,1,1,1,1],
[0,1,1,1,1,1,1,1,0,1,1,1,1,1,1,1,1,1,1,1],
[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1],
[0,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,1,1],
[0,1,0,0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,1],
[0,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0],
], 2)


test([[0, 0, 0, 0, 0, 0],
      [1, 1, 1, 1, 1, 0],
      [0, 0, 0, 0, 0, 0],
      [0, 1, 1, 1, 1, 1],
      [0, 1, 1, 1, 1, 1],
      [0, 0, 0, 0, 0, 0]], 3)

test([[0, 0, 0, 0, 0, 0],
      [0, 1, 1, 1, 1, 0],
      [0, 0, 0, 0, 0, 0],
      [0, 1, 1, 1, 1, 1],
      [0, 1, 1, 1, 1, 1],
      [0, 0, 0, 0, 0, 0]], 4)

test([[0, 1, 0, 0, 0, 0, 1],
      [0, 1, 1, 1, 1, 0, 1],
      [0, 0, 0, 0, 0, 0, 1],
      [0, 1, 1, 1, 0, 1, 1],
      [0, 1, 0, 0, 0, 1, 1],
      [0, 1, 0, 1, 0, 1, 1],
      [0, 0, 0, 1, 0, 0, 0]], 5)

test([[0, 1, 0, 0, 0, 1, 1],
      [0, 1, 1, 1, 0, 0, 0],
      [0, 0, 0, 0, 0, 1, 0],
      [0, 1, 1, 1, 1, 1, 0],
      [0, 1, 0, 0, 0, 1, 0],
      [0, 1, 0, 1, 0, 1, 0],
      [0, 0, 0, 1, 0, 0, 0]], 6)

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
