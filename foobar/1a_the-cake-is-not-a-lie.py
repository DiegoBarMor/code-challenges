def solution(s):
    l = len(s)
    for f_size in range(1, l): # f_size: size of substring from s
        if l % f_size: continue # fragments must be equally sized
        n_of_frags = l // f_size # number of equally sized substrings obtained
        success = True # control boolean for checking success status of next loop
        for i in range(n_of_frags):
            if not i: frag_0 = s[:f_size] # establish first substring as frag_0
            else:
                frag_1 = s[f_size * i : f_size * (i + 1)] # establish next substring as frag_1
                if frag_1 != frag_0:
                    success = False; break # abandon current string division due to 2 fragments not being equal
                frag_0 = frag_1
        if success: return n_of_frags # the loop was exited without breaking out, it means frag_1 == frag_0 for all fragments
    return 1 # no solution was found, can't divide the string

#### TEST ZONE
import random, string
for _ in range(10):
    s = "".join(random.choices(string.ascii_uppercase + string.digits, k=20))
    print(solution(s))
# print(solution("abcabcabcabc"))
# print(solution("abccbaabccba"))

"""
The cake is not a lie!
======================

Commander Lambda has had an incredibly successful week: the first test of the LAMBCHOP doomsday device was completed AND Lambda set a new personal high score in Tetris. To celebrate, the Commander ordered cake for everyone -- even the lowliest of minions! But competition among minions is fierce, and if you don't cut exactly equal slices of cake for everyone you'll get in big trouble.

The cake is round, and decorated with M&Ms in a circle around the edge. But while the rest of the cake is uniform, the M&Ms are not: there are multiple colors, and every minion must get exactly the same sequence of M&Ms. Commander Lambda hates waste and will not tolerate any leftovers, so you also want to make sure you can serve the entire cake.

To help you best cut the cake, you have turned the sequence of colors of the M&Ms on the cake into a string: each possible letter (between a and z) corresponds to a unique color, and the sequence of M&Ms is given clockwise (the decorations form a circle around the outer edge of the cake).

Write a function called solution(s) that, given a non-empty string less than 200 characters in length describing the sequence of M&Ms, returns the maximum number of equal parts that can be cut from the cake without leaving any leftovers.
"""

"""
-- Python cases --
Input:
solution.solution("abcabcabcabc")
Output:
    4

Input:
solution.solution("abccbaabccba")
Output:
    2
"""


#####################################################################################################################################
##### VERSION 3 (14 lines)
# def solution(s):
#     l = len(s)
#     for f_size in range(1, l): # f_size: size of substring from s
#         if l % f_size: continue # fragments must be equally sized
#         n_of_frags = l // f_size # number of equally sized substrings obtained
#         for i in range(n_of_frags):
#             if not i: frag_0 = s[:f_size] # establish first substring as frag_0
#             else:
#                 frag_1 = s[f_size * i : f_size * (i + 1)] # establish next substring as frag_1
#                 if frag_1 != frag_0: break # abandon current string division due to 2 fragments not being equal
#                 frag_0 = frag_1
#         if i == n_of_frags - 1: # the loop was exited without breaking out, it means frag_1 == frag_0 for all fragments
#             return n_of_frags
#     return 1 # no solution was found, can't divide the string





# ######### VERSION 2 (16 lines)
# def solution(s):
#     #### PART I: get the prime components of l (except l), for dividing s in equally sized substrings
#     l = len(s);    prime_components = [i for i in range(1,l) if not l % i]
#
#     #### PART II
#     for p in prime_components:
#         n_of_frags = l // p
#         for i in range(n_of_frags):
#             if not i: frag_0 = s[:p]
#             else:
#                 frag_1 = s[p * i : p * (i + 1)]
#                 if frag_1 != frag_0: break
#                 frag_0 = frag_1
#         if i == n_of_frags - 1: # the loop was exited without breaking out, it means frag_1 == frag_0 for all fragments
#             return l // p
#     return 1 # no solution was found, can't divide the string
#


####### VERSION 1 (21 lines)
# def solution(s):
#     l = len(s)
#
#     #### PART I: get the prime components of l (except l), for dividing s in equally sized substrings
#     prime_components = [i for i in range(1,l) if not l % i]
#     isSolution = [True for _ in prime_components]
#
#     #### PART II
#     for i,p in enumerate(prime_components):
#         n_of_frags = l // p
#         for j in range(n_of_frags):
#             if not j: frag_0 = s[:p]
#             else:
#                 frag_1 = s[p * j : p * (j + 1)]
#                 if frag_1 != frag_0:
#                     isSolution[i] = False; break
#                 frag_0 = frag_1
#
#     #### PART III
#     for i,b in enumerate(isSolution):
#         if b: return l // prime_components[i]
#     return 1
