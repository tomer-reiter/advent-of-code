from util import *
from math import prod

# input_list: list[str]
def solve(input_list):
    counts = [(x, input_list.count(x)) for x in set(input_list)]
    counts.sort(key=lambda t: t[1], reverse=True)
    return prod(map(lambda t: int(t[0]), counts[0:3])), prod(map(lambda t: int(t[0]), counts[-3:]))

sample_input = get_list_of_strings("sample_input_puzzle_1.txt")
sample_p1, sample_p2 = solve(sample_input)
print(f"Part 1 answer for sample input: {sample_p1}")
print(f"Part 2 answer for sample input: {sample_p2}")

input = get_list_of_strings("input_puzzle_1.txt")
p1, p2 = solve(input)
print(f"Part 1 final answer: {p1}")
print(f"Part 2 final answer: {p2}")