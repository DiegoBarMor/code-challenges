import random

def solution(start, length, output = 0): # 11 lines, O(length)
    def xor_predictor(n, l): ### predicts the value of n ^ (n + 1) ^ (n + 2) ^ ... ^ (n + l)
        if l == 1:     return n
        if n % 2:
            if l % 2:  return n - (l // 2) % 2              ### case 1a: n is odd,  l is odd
            k = l - 1; return (n + k) ^ xor_predictor(n, k) ### case 1b: n is odd,  l is even
        if not l % 2:  return (l // 2) % 2                  ### case 2b: n is even, l is even
        k = l // 2;    return n + 2 * k + k % 2             ### case 2a: n is even, l is odd

    for i in range(length): output ^= xor_predictor(start + i * length, length - i)
    return output

    """ n is odd                     * represents some pattern related to binary
    n               1
        *           2
    n-1             3   2
        *           4
    n               5   4
        *           6
    n-1             7   6
    ...
    """

    """ n is even
    n               1
            1       2
    n + 3           3   2
            0       4
    (n + 3) + 1     5   4
            1       6
    (n + 4) + 3     7   6
    ...
    """


def sol_(start, length):
    output = 0
    for i in range(length):
        for j in range(length - i):
            n = start + i * length + j
            output ^= n
        #     print(n,bin(n), "|||", output, bin(output))
        # print("-----")
    return output


"""
l-1 = k                          summed
0    n                           0              k * 2
1    n + 3                           3 = 2+1   (k * 2) + 1
2    n + 3 + 1                   4
3    n + 3 + 1 + 3                   7 = 6+1
4    n + 3 + 1 + 3 + 1           8
5    n + 3 + 1 + 3 + 1 + 3           11 = 10+1
6    n + 3 + 1 + 3 + 1 + 3 +  1  12
7                                    15 = 14+1
8                                16
"""


def test(*args): print(solution(*args), "\n--------")
def verif(*args): print(solution(*args) == sol_(*args), solution(*args), "|||||", sol_(*args), "\n--------")

# test(17,4)

# verif(0, 3)
# verif(17, 4)
# verif(7,1)
#
# verif(2000000000-20, 3)
# verif(112521, 20)


for i in range(100):
    n = random.randint(0,2000000)
    l = random.randint(1,50)
    s,s_ = solution(n,l), sol_(n,l)
    if s != s_:
        print(n, l, s, s_)
        print("+++++++++++++++++")

# n = 1337304
# l = 4
# print(sol_(n,l))
# print("+++++++++++++++++")
# print(solution(n,l))

# fails at
# n       l s s_
# 1337304 4 59 58


# def check(n,l):
# 	o = 0
# 	for i in range(n, n+l):
# 		o ^= i
# 		print(i,bin(i), "|||", o, bin(o))


"""
Queue To Do
===========

You're almost ready to make your move to destroy the LAMBCHOP doomsday device, but the security checkpoints that guard the underlying systems of the LAMBCHOP are going to be a problem. You were able to take one down without tripping any alarms, which is great! Except that as Commander Lambda's assistant, you've learned that the checkpoints are about to come under automated review, which means that your sabotage will be discovered and your cover blown -- unless you can trick the automated review system.

To trick the system, you'll need to write a program to return the same security checksum that the bunny trainers would have after they would have checked all the workers through. Fortunately, Commander Lambda's desire for efficiency won't allow for hours-long lines, so the trainers at the checkpoint have found ways to quicken the pass-through rate. Instead of checking each and every worker coming through, the bunny trainers instead go over everyone in line while noting their worker IDs, then allow the line to fill back up. Once they've done that they go over the line again, this time leaving off the last worker. They continue doing this, leaving off one more worker from the line each time but recording the worker IDs of those they do check, until they skip the entire line, at which point they XOR the IDs of all the workers they noted into a checksum and then take off for lunch. Fortunately, the workers' orderly nature causes them to always line up in numerical order without any gaps.

For example, if the first worker in line has ID 0 and the security checkpoint line holds three workers, the process would look like this:
0 1 2 /
3 4 / 5
6 / 7 8
where the trainers' XOR (^) checksum is 0^1^2^3^4^6 == 2.

Likewise, if the first worker has ID 17 and the checkpoint holds four workers, the process would look like:
17 18 19 20 /
21 22 23 / 24
25 26 / 27 28
29 / 30 31 32
which produces the checksum 17^18^19^20^21^22^23^25^26^29 == 14.

All worker IDs (including the first worker) are between 0 and 2000000000 inclusive, and the checkpoint line will always be at least 1 worker long.

With this information, write a function solution(start, length) that will cover for the missing security checkpoint by outputting the same checksum the trainers would normally submit before lunch. You have just enough time to find out the ID of the first worker to be checked (start) and the length of the line (length) before the automatic review occurs, so your program must generate the proper checksum with just those two values.
"""

"""
-- Python cases --
Input:
solution.solution(0, 3)
Output:
    2

Input:
solution.solution(17, 4)
Output:
    14
"""

"""
If both bits are the same, XOR outputs 0. If the bits are different, XOR outputs 1.

0 ^ 0 = 0
0 ^ 1 = 1
1 ^ 0 = 1
1 ^ 1 = 0

"""

"""     xor
        00000
10001   10001
10010   00011
10011   10000
10100   00100
...
"""

### VERSION 3 (19 lines) O(length)
# def solution(start, length):
#     def xor_predictor(n, l): ### predicts the value of n ^ (n + 1) ^ (n + 2) ^ ... ^ (n + l)
#         if l == 1: return n
#         if n % 2:                 # case 1:  n is odd
#             if l % 2:           ### case 1a: l is odd
#                 return n - (l // 2) % 2
#             else:               ### case 1b: l is even
#                 k = l - 1
#                 return (n + k) ^ xor_predictor(n, k)
#         else:                     # case 2:  n is even
#             if l % 2:           ### case 2a: l is odd
#                 k = l // 2
#                 return n + 2 * k + k % 2
#             else:               ### case 2b: l is even
#                 return (l // 2) % 2
#
#     output = 0
#     for i in range(length): output ^= xor_predictor(start + i * length, length - i)
#     return output

#     """ n is odd                     * represents some pattern related to binary
#     n               1
#         *           2
#     n-1             3   2
#         *           4
#     n               5   4
#         *           6
#     n-1             7   6
#     ...
#     """
#
#     """ n is even
#     n               1
#             1       2
#     n + 3           3   2
#             0       4
#     (n + 3) + 1     5   4
#             1       6
#     (n + 4) + 3     7   6
#     ...
#     """

### VERSION 2 (47 lines) O(length)
# def solution(start, length):
#     def artificial_xor(n, l):
#         if l == 1: return n
#         if n % 2: # case 1: n is odd
#             if l % 2: # case 1a: l is odd
#                 return n - int((l // 2) % 2) # could also analyze the bin()
#             else:     # case 1b: l is even
#                 return (n+l-1) ^ artificial_xor(n, (l - 1))
#
#             """                     * represents some pattern related to binary
#             n               1
#                 *           2
#             n-1             3   2
#                 *           4
#             n               5   4
#                 *           6
#             n-1             7   6
#             ...
#             """
#         else:     # case 2: n is even
#             if l % 2: # case 2a: l is odd
#                 k = (l - 1) // 2
#                 # return n + 2 * k + (int((k // 2) % 2))
#                 return n + 2 * k + int(k % 2)
#             else:     # case 2b: l is even
#                 return int((l // 2) % 2)
#
#             """
#             n               1
#                     1       2
#             n + 3           3   2
#                     0       4
#             (n + 3) + 1     5   4
#                     1       6
#             (n + 4) + 3     7   6
#             ...
#             """
#
#     output = 0
#     # print("new_start | length - i | output")
#     for i in range(length):
#         new_start = start + i * length
#         output ^= artificial_xor(new_start, length - i)
#         # print(new_start, length - i, output)
#     return output


### VERSION 1 (6 lines) O(length ** 2 - 1)
# def solution(start, length):
#     output = 0
#     for i in range(length):
#         for j in range(length - i):
#             output ^= start + i * length + j
#     return output
