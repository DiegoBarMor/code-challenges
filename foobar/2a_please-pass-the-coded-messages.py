def solution(L):
    pure3s = [0, 0, 0, 0] # [0, 3, 6, 9]
    sticks = [0, 0, 0]    # [1, 4, 7]   these lists are what indexes represent
    rounds = [0, 0, 0]    # [2, 5, 8]   actual values portrayed are counts!
    all_lists = [pure3s, sticks, rounds]
    all_count = [0,      0,      0];        output = ""

    for n in L: # fill the counters according to the given values in L
        all_lists[n % 3][n // 3] += 1
        all_count[n % 3] += 1

    for i,j in [(1,2), (2,1)]: # consider optimal combinations of sticks and rounds (eg 2211 is better than 222)
        if (all_count[i] % 3 == 2) and (all_count[j] >= 3):
            all_count[j] -= 1; break

    res_sticks, res_rounds = all_count[1] % 3, all_count[2] % 3
    if res_sticks != res_rounds: # restrict the use of digits to just those that apport to the multiple of 3 output
        min_res = min(res_sticks, res_rounds)
        all_count[1] = (all_count[1] - res_sticks) + min_res
        all_count[2] = (all_count[2] - res_rounds) + min_res

    for _ in range(pure3s[3]): output += "9" # add manually the nines, as they aren't included in the next loops

    for i in (2, 1, 0): # less verbose than range(2, -1, -1). 2: rounds; 1: sticks; 2: pure3s
        for j in (2, 1, 0): # 2: (8, 7, 6); 1: (5, 4, 3); 0: (2, 1, 0)
            while all_count[j] and all_lists[j][i]: # add integers from 9 to 0 according to the counters all_count, pure3s, sticks, rounds
                output += str(3 * i + j)
                all_lists[j][i] -= 1
                all_count[j] -= 1

    if not output: return 0
    return int(output)

print(solution([3, 1, 4, 1]))
print(solution([3, 1, 4, 1, 5, 9]))
print(solution([1,2,3,4,5,6,7,8,9,0,4,3,6,6,5,6]))
# print("----------------------")
print(solution([2, 2, 7]))
print(solution([4, 1]))
print(solution([6]))
print(solution([]))



# 222 ...... 22
# 111 ...... 11

"""
Please Pass the Coded Messages
==============================

You need to pass a message to the bunny workers, but to avoid detection, the code you agreed to use is... obscure, to say the least. The bunnies are given food on standard-issue plates that are stamped with the numbers 0-9 for easier sorting, and you need to combine sets of plates to create the numbers in the code. The signal that a number is part of the code is that it is divisible by 3. You can do smaller numbers like 15 and 45 easily, but bigger numbers like 144 and 414 are a little trickier. Write a program to help yourself quickly create large numbers for use in the code, given a limited number of plates to work with.

You have L, a list containing some digits (0 to 9). Write a function solution(L) which finds the largest number that can be made from some or all of these digits and is divisible by 3. If it is not possible to make such a number, return 0 as the solution. L will contain anywhere from 1 to 9 digits. The same digit may appear multiple times in the list, but each element in the list may only be used once.
"""

"""
-- Python cases --
Input:
solution.solution([3, 1, 4, 1])
Output:
    4311

Input:
solution.solution([3, 1, 4, 1, 5, 9])
Output:
    94311
"""
########### VERSION 2
# def solution(L): 34 lines
#     output = ""
#     pure3s = [0, 0, 0, 0] # [0, 3, 6, 9]
#     sticks = [0, 0, 0]    # [1, 4, 7]   these lists are what indexes represent
#     rounds = [0, 0, 0]    # [2, 5, 8]   actual values portrayed are counts!
#     all_lists = [pure3s, sticks, rounds]
#     all_count = [0,      0,      0]
#
#     for n in L:
#         all_lists[n % 3][n // 3] += 1
#         all_count[n % 3] += 1
#
#     for i,j in [(1,2), (2,1)]:
#         if (all_count[i] % 3 == 2) and (all_count[j] >= 3):
#             all_count[j] -= 1; break
#
#     res_sticks, res_rounds = all_count[1] % 3, all_count[2] % 3
#     if res_sticks != res_rounds:
#         min_res = min(res_sticks, res_rounds)
#         all_count[1] = (all_count[1] - res_sticks) + min_res
#         all_count[2] = (all_count[2] - res_rounds) + min_res
#
#     for _ in range(pure3s[3]):
#         output += "9"; all_count[0] -= 1
#
#     for i in (2, 1, 0): # less verbose than range(2, -1, -1). 2: rounds; 1: sticks; 2: pure3s
#         for j in (2, 1, 0): # 2: (8, 7, 6); 1: (5, 4, 3); 0: (2, 1, 0)
#             while all_count[j] and all_lists[j][i]: # add integers from 9 to 0 according to the counters all_count, pure3s, sticks, rounds
#                 output += str(3 * i + j)
#                 all_lists[j][i] -= 1
#                 all_count[j] -= 1
#
#     if not output: return 0
#     return int(output)


##### VERSION 1
# def solution(L): (47 lines)
#     pure3s = [0 for _ in range(4)] # [0, 3, 6, 9]
#     sticks = [0 for _ in range(3)] # [1, 4, 7]   these lists are what indexes represent
#     rounds = [0 for _ in range(3)] # [2, 5, 8]   actual values portrayed are counts!
#     all_lists = [pure3s, sticks, rounds]
#     all_count = [0,      0,      0]
#
#     for n in L:
#         all_lists[n % 3][n // 3] += 1
#         all_count[n % 3] += 1
#
#     for i,j in [(1,2), (2,1)]:
#         if all_count[i] % 3 == 2:
#             if all_count[j] >= 3:
#                 all_count[j] -= 1; break
#
#     residual_sticks = all_count[1] % 3
#     residual_rounds = all_count[2] % 3
#     if residual_sticks != residual_rounds:
#         # print("!!!!", residual_sticks, residual_rounds)
#         min_residual = min(residual_sticks, residual_rounds)
#         # print("----", all_count)
#         all_count[1] = (all_count[1] - residual_sticks) + min_residual
#         all_count[2] = (all_count[2] - residual_rounds) + min_residual
#         # print("----", all_count)
#
#
#     output = ""
#     for _ in range(pure3s[3]):
#         output += "9"; all_count[0] -= 1
#
#     for i in range(2, -1, -1):
#         for j in range(2, -1, -1):
#             while all_count[j] and all_lists[j][i]:
#                 if not all_lists[j][i]: break
#                 output += str(3 * i + j)
#
#                 all_lists[j][i] -= 1
#                 all_count[j] -= 1
#
#     if not output: return 0
#     return int(output)
#     # print(L)
#     # print(output)
#
#     # print(*all_lists, sep = "\n")
#     # print(tuple(all_count))
