import numpy as np
from fractions import Fraction

known_determinants = {}

def minor_matrix(m, l, i, j):
    bool_m = np.full((l, l), True)
    bool_m[i,:] = False
    bool_m[:,j] = False
    return m[bool_m].reshape((l - 1, l - 1))

def determinant_matrix(m):
    global known_determinants
    l = len(m)

    if not l:  return Fraction(1,1)
    if l == 1: return m[0]

    flat = tuple((e.numerator, e.denominator) for e in m.flatten())
    known_det = known_determinants.get(flat)
    if not (known_det is None): return known_det # determinant was already calculated before

    if l == 2: return (m[0,0] * m[1,1]) - (m[0,1] * m[1,0])
    if l == 3: return ((m[0,0] * m[1,1] * m[2,2] + m[1,0] * m[2,1] * m[0,2] + m[2,0] * m[0,1] * m[1,2])
                      -(m[2,0] * m[1,1] * m[0,2] + m[0,0] * m[2,1] * m[1,2] + m[1,0] * m[0,1] * m[2,2]))

    output = Fraction(0,1)
    for j in range(l):
        minor = minor_matrix(m, l, 0, j)
        output += determinant_matrix(minor) * m[0,j] * Fraction(-1 if j % 2 else 1, 1)
    known_determinants[flat] = output
    return output

def cofactor_matrix(m):
    l = len(m)
    if l == 2:
        cofactor_m = np.flip(m) # [a b]
        cofactor_m[0,1] *= -1   # [c d] becomes
        cofactor_m[1,0] *= -1           # [ d -c]
        return cofactor_m               # [-b  a]

    cofactor_m = []
    for i in range(l):
        cofactor_m.append([])
        for j in range(l):
            minor = minor_matrix(m, l, i, j)
            cofactor = determinant_matrix(minor) * Fraction(-1 if (i + j) % 2 else 1, 1)
            cofactor_m[-1].append(cofactor)
    return np.array(cofactor_m)

def solution(m):
    ########## PART 0: Basic observations of the matrix
    bools = np.array([np.any(np.array(row)) for row in m])
    transitions = len(bools[bools]) # how many rows are actual transient states
    if not transitions: return [1] + [0 for _ in range(len(m) - 1)] + [1] # if there are no transient states, the solution is straightforward

    ########## PART I: Reordering of the matrix
    states_trans, posits_trans = [], [] # transient states
    states_statc, posits_statc = [], [] # absorbing states
    for i,row in enumerate(m):
        if np.any(np.array(row)):
            states_trans.append(row); posits_trans.append(i)
        else:
            states_statc.append(row); posits_statc.append(i)
    proper_m = np.array(states_trans + states_statc) # puts all transient states at the start, and absorbing states afterwards (rows)
    proper_m = proper_m[:, posits_trans + posits_statc] # adjusts the columns to portray the new row order

    ########## PART II: Normalizing the values for each row of the matrix
    fractions = []
    for row in proper_m:
        denom = max(sum(row), 1)
        fractions.append([Fraction(n, denom) for n in row])
    fractions = np.array(fractions)

    ########## PART III: Getting the probablities of getting into the absorbing ("stationary") states
    Q = fractions[:transitions,:transitions] # transitioning from some transient state to another
    R = fractions[:transitions,transitions:] # transitioning from some transient state to some absorbing state
    I = np.array([[Fraction(i == j, 1) for i in range(transitions)] for j in range(transitions)]) # identity matrix

    A = I - Q
    N = np.transpose(cofactor_matrix(A)) / determinant_matrix(A) # inverse_matrix = adjoint_matrix / determinant_matrix
    B = np.dot(N[0,:], R) # probability of being absorbed in each absorbing state when starting from transient state 0 (starting point)

    ########## PART IV: Finding Least Common Multiple (lcm)
    denoms = list(set([frac.denominator for frac in B]))
    denoms_a = np.array(denoms)
    while not np.all(denoms_a == denoms_a[0]): # the loop stops when all elements of the array are the same
        index_min = np.argmin(denoms_a)
        denoms_a[index_min] += denoms[index_min]
    lcm = denoms_a[0]

    ########## PART V: returning the output list of interest
    return [frac.numerator * lcm // frac.denominator for frac in B] + [lcm]


# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
import time
def test(n, inpt, expected_output, disabled = False):
    if disabled: return
    start = time.time()
    output = solution(inpt)
    if output == expected_output:
        print(f">>> Test {n} passed: {output}, in {time.time() - start} seconds")
    else:
        print(f"+++++++++++++++ Case {n}")
        print(f"Expected:\n{expected_output}")
        print(f"Got:\n{output}")
        print(f"+++++++++++++++ Case {n}")

test(1, [
    [0, 2, 1, 0, 0],
    [0, 0, 0, 3, 4],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0]
    ], [7, 6, 8, 21])
test(2, [
    [0, 1, 0, 0, 0, 1],
    [4, 0, 0, 3, 2, 0],
    [0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0]
    ], [0, 3, 2, 9, 14])
test(3, [
    [0, 0, 0, 0, 1, 1],
    [0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0],
    [4, 0, 2, 3, 0, 0],
    [0, 0, 0, 0, 0, 0]
    ], [0, 2, 3, 9, 14])
test(4, [
    [0, 7, 0, 17, 0, 1, 0, 5, 0, 2],
    [0, 0, 29, 0, 28, 0, 3, 0, 16, 0],
    [0, 3, 0, 0, 0, 1, 0, 0, 0, 0],
    [48, 0, 3, 0, 0, 0, 17, 0, 0, 0],
    [0, 6, 0, 0, 0, 1, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    ], [4, 5, 5, 4, 2, 20])
test(5, [
    [1, 1],
    [0, 0],
    ], [1, 1])
test(6, [
    [0, 1, 1],
    [0, 1, 1],
    [0, 0, 0],
    ], [1, 1])
test(7, [
    [0, 0, 0, 1],
    [1, 1, 1, 1],
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    ], [0, 1, 1])
test(8, [
    [0],
    ], [1, 1])
test(9, [
    [0, 7, 0, 17, 0, 1, 0, 5, 0, 2],
    [0, 0, 29, 0, 28, 0, 3, 0, 16, 0],
    [0, 3, 0, 0, 0, 1, 0, 0, 0, 0],
    [48, 0, 3, 0, 0, 0, 17, 0, 0, 0],
    [0, 6, 0, 0, 0, 1, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 7, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 8, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    ], [1011, 1779, 310, 3100])


# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++





"""
Doomsday Fuel
=============

Making fuel for the LAMBCHOP's reactor core is a tricky process because of the exotic matter involved. It starts as raw ore, then during processing, begins randomly changing between forms, eventually reaching a stable form. There may be multiple stable forms that a sample could ultimately reach, not all of which are useful as fuel.

Commander Lambda has tasked you to help the scientists increase fuel creation efficiency by predicting the end state of a given ore sample. You have carefully studied the different structures that the ore can take and which transitions it undergoes. It appears that, while random, the probability of each structure transforming is fixed. That is, each time the ore is in 1 state, it has the same probabilities of entering the next state (which might be the same state).  You have recorded the observed transitions in a matrix. The others in the lab have hypothesized more exotic forms that the ore can become, but you haven't seen all of them.

Write a function solution(m) that takes an array of array of nonnegative ints representing how many times that state has gone to the next state and return an array of ints for each terminal state giving the exact probabilities of each terminal state, represented as the numerator for each state, then the denominator for all of them at the end and in simplest form. The matrix is at most 10 by 10. It is guaranteed that no matter which state the ore is in, there is a path from that state to a terminal state. That is, the processing will always eventually end in a stable state. The ore starts in state 0. The denominator will fit within a signed 32-bit integer during the calculation, as long as the fraction is simplified regularly.

For example, consider the matrix m:
[
  [0,1,0,0,0,1],  # s0, the initial state, goes to s1 and s5 with equal probability
  [4,0,0,3,2,0],  # s1 can become s0, s3, or s4, but with different probabilities
  [0,0,0,0,0,0],  # s2 is terminal, and unreachable (never observed in practice)
  [0,0,0,0,0,0],  # s3 is terminal
  [0,0,0,0,0,0],  # s4 is terminal
  [0,0,0,0,0,0],  # s5 is terminal
]
So, we can consider different paths to terminal states, such as:
s0 -> s1 -> s3
s0 -> s1 -> s0 -> s1 -> s0 -> s1 -> s4
s0 -> s1 -> s0 -> s5
Tracing the probabilities of each, we find that
s2 has probability 0
s3 has probability 3/14
s4 has probability 1/7
s5 has probability 9/14
So, putting that together, and making a common denominator, gives an answer in the form of
[s2.numerator, s3.numerator, s4.numerator, s5.numerator, denominator] which is
[0, 3, 2, 9, 14].
"""


"""
-- Python cases --
Input:
solution.solution([[0, 2, 1, 0, 0], [0, 0, 0, 3, 4], [0, 0, 0, 0, 0], [0, 0, 0, 0,0], [0, 0, 0, 0, 0]])
Output:
    [7, 6, 8, 21]

Input:
solution.solution([[0, 1, 0, 0, 0, 1], [4, 0, 0, 3, 2, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0]])
Output:
    [0, 3, 2, 9, 14]
"""
