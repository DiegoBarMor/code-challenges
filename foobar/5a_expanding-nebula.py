from collections import defaultdict, Counter

def solution(g):   # vvv given a vertical 1x2 half of a previous-state 2x2 box, maps to the possible other halves to allow for the 1x1...
    other_halves = {'a':["ad", "bc"], 'b':["bcd", "a"], 'c':["bcd", "a"], 'd':["abcd", ""]} # ...current-state cell (False:0, True:1)
    histories = [] # must iterate over transposed g because PART_I is memory expensive (storing the histories) in...
                   #... the form O(4^len(row)), and there can be up to 50 rows (vs just 9 cols)
    for i,row in enumerate(map(list, zip(*g))): # vvv init the history of sequences and their respective UP (U) and DOWN (D) representations
        histories.append([ [('a', '0', '0'), ('b', '1', '0'), ('c', '0', '1'), ('d', '1', '1')] ])
        U2D = defaultdict(list) # for mapping the UPs in history to their possible DOWNs (1 or more)

        for j,cell in enumerate(row): ##### PART_I: ASSEMBLING ALL THE PLAUSIBLE VALID nx2 SEQUENCES FOR EACH ROW
            histories[i].append([])
            for seq_hist, U_hist, D_hist in histories[i][j]: # all possible valid histories up until the previous cell
                for half in other_halves[seq_hist[-1]][int(cell)]: # only need to consider the last element (1x2 half) of each sequence
                    up   = U_hist + {'a':'0', 'b':'1', 'c':'0', 'd':'1'}[half] # the halves are converted to their...
                    down = D_hist + {'a':'0', 'b':'0', 'c':'1', 'd':'1'}[half] # ...U/D representations
                    histories[i][j+1].append((seq_hist + half, up, down))
                    if j == len(row) - 1: U2D[up].append(down) # only need to consider the mapping for the last collection of possibilities

        ##### PART_II: COUNTING HOW MANY SEQUENCES OF CONSECUTIVE ROWS ARE VALID
        if not i: D_count_1 = Counter(l[2] for l in histories[0][j+1]) # at the beginning, just count the D instances of the first row
        else:
            D_count_0 = D_count_1.copy() # D_count for the row with index i-1 --> row_0, u0, d0
            D_count_1 = defaultdict(int) # D_count for the row with index i   --> row_1, u1, d1
            for d0_u1 in set(D_count_0.keys()) & set(U2D.keys()): # consider the amount of valid intersections between d0 and u1, and...
                for d1 in U2D[d0_u1]: D_count_1[d1] += D_count_0[d0_u1] # ...possible d1s for a given u0, to count the valid d1s of the row

    return sum(D_count_1.values()) # result is the total count of legal D representations for the last row

# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
def test(n, expected_output, *inpt):
    import time

    start = time.time()
    out = solution(*inpt)
    end = time.time()
    elapsed = round(end - start, 3)

    if out == expected_output:
        print(f"... Test {n} returned correct output: {out}. Elapsed: {elapsed}")
    else:
        print(f"XXX Test {n} returned {out} instead of expected {expected_output}. Elapsed: {elapsed}")



test(0.0,   4,  [[True]]               )
test(0.1,   12, [[False]]              )
test(1,     6,  [[True, True]]         )
test(2,     8,  [[True, True, True]]   )
test(3,     8,  [[True, False, True]])
test(4,     16, [[True, True, False]])
test(5,     38, [[False, False]])
test(6,     12, [[True, True, True, True]])

test(3.1, 8, [[True], [False], [True]])
test(5,  38, [[False], [False]])

test(8, 8, [[True, True], [True, True]]              )
test(9, 20, [[False, True], [False, True]]           )

test(10, 11567, [[True, True, False, True, False, True, False, True, True, False], [True, True, False, False, False, False, True, True, True, False], [True, True, False, False, False, False, False, False, False, True], [False, True, False, False, False, False, True, True, False, False]])
test(11, 4, [[True, False, True], [False, True, False], [True, False, True]])
test(12, 254, [[True, False, True, False, False, True, True, True], [True, False, True, False, False, False, True, False], [True, True, True, False, False, False, True, False], [True, False, True, False, False, False, True, False], [True, False, True, False, False, True, True, True]])

# test(13, None, [[0] * 50] * 9)
test(14, 100663356, [[1] * 50] * 9)

# test(13, None, [[0] * 9] * 50)
# test(14, 100663356, [[1] * 9] * 50)

"""
Expanding Nebula
================

You've escaped Commander Lambda's exploding space station along with numerous escape pods full of bunnies. But -- oh no! -- one of the escape pods has flown into a nearby nebula, causing you to lose track of it. You start monitoring the nebula, but unfortunately, just a moment too late to find where the pod went. However, you do find that the gas of the steadily expanding nebula follows a simple pattern, meaning that you should be able to determine the previous state of the gas and narrow down where you might find the pod.

From the scans of the nebula, you have found that it is very flat and distributed in distinct patches, so you can model it as a 2D grid. You find that the current existence of gas in a cell of the grid is determined exactly by its 4 nearby cells, specifically, (1) that cell, (2) the cell below it, (3) the cell to the right of it, and (4) the cell below and to the right of it. If, in the current state, exactly 1 of those 4 cells in the 2x2 block has gas, then it will also have gas in the next state. Otherwise, the cell will be empty in the next state.

For example, let's say the previous state of the grid (p) was:
.O..
..O.
...O
O...

To see how this grid will change to become the current grid (c) over the next time step, consider the 2x2 blocks of cells around each cell.  Of the 2x2 block of [p[0][0], p[0][1], p[1][0], p[1][1]], only p[0][1] has gas in it, which means this 2x2 block would become cell c[0][0] with gas in the next time step:
.O -> O
..

Likewise, in the next 2x2 block to the right consisting of [p[0][1], p[0][2], p[1][1], p[1][2]], two of the containing cells have gas, so in the next state of the grid, c[0][1] will NOT have gas:
O. -> .
.O

Following this pattern to its conclusion, from the previous state p, the current state of the grid c will be:
O.O
.O.
O.O

Note that the resulting output will have 1 fewer row and column, since the bottom and rightmost cells do not have a cell below and to the right of them, respectively.

Write a function solution(g) where in_m is an array of array of bools saying whether there is gas in each cell (the current scan of the nebula), and return an int with the number of possible previous states that could have resulted in that grid after 1 time step.  For instance, if the function were given the current state c above, it would deduce that the possible previous states were p (given above) as well as its horizontal and vertical reflections, and would return 4. The width of the grid will be between 3 and 50 inclusive, and the height of the grid will be between 3 and 9 inclusive.  The solution will always be less than one billion (10^9).
"""

"""
-- Python cases --
Input:
solution.solution([[True, True, False, True, False, True, False, True, True, False], [True, True, False, False, False, False, True, True, True, False], [True, True, False, False, False, False, False, False, False, True], [False, True, False, False, False, False, True, True, False, False]])
Output:
    11567

Input:
solution.solution([[True, False, True], [False, True, False], [True, False, True]])
Output:
    4

Input:
solution.solution([[True, False, True, False, False, True, True, True], [True, False, True, False, False, False, True, False], [True, True, True, False, False, False, True, False], [True, False, True, False, False, False, True, False], [True, False, True, False, False, True, True, True]])
Output:
    254
"""
