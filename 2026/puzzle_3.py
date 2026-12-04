from util import *
from itertools import combinations

# input_list: list[str]
def solve(input_list):
    # r: [c | (r, c) is a tree]
    trees_by_row, trees, square_count = dict(), [], 0
    for r in range(len(input_list)):
        # This will help every row be non-empty for the later step
        trees_by_row[r] = []
        for c in range(len(input_list[0])):
            if input_list[r][c] == "#":
                trees_by_row[r] = trees_by_row[r] + [c]
                trees.append((r,  c))
    t_set = set(trees)
    for r in range(len(input_list)):
        for c1, c2 in combinations(trees_by_row[r], 2):
            d = abs(c1 - c2)
            if c1 != c2 and (r + d, c1) in t_set and (r + d, c2) in t_set:
                square_count += 1
    squares_count_2 = 0
    for p1, p2 in combinations(trees, 2):
        v = add_tuples(p2, scalar_multiply(-1, p1))
        orth_v = (-v[1], v[0])
        p3 = add_tuples(p1, orth_v)
        p4 = add_tuples(p3, v)
        if p3 in t_set and p4 in t_set:
            squares_count_2 += 1
    # We exactly double count the squares using the method for p2 above, 
    # since trees is lexicographically ordered
    return square_count, squares_count_2 // 2

# Runs in under 2s on my machine
sample_input = get_list_of_strings("sample_input_puzzle_3.txt")
sample_p1, sample_p2 = solve(sample_input)
print(f"Part 1 answer for sample input: {sample_p1}")
print(f"Part 2 answer for sample input: {sample_p2}")

input = get_list_of_strings("input_puzzle_3.txt")
p1, p2 = solve(input)
print(f"Part 1 final answer: {p1}")
print(f"Part 2 final answer: {p2}")