from util import *

def fewest_instructions(s):
    for i in range(1, len(s) + 1):
        chunks = [{c for c in s[j::i] if c != "?"} for j in range(i)]
        if all([len(S) <= 1 for S in chunks]):
            return i

# input_list: list[str]
def solve(input_list):
    return (
        sum([fewest_instructions(barcode) for barcode in input_list]), 
        fewest_instructions("".join(input_list)),
    )

# Runs in just over 1s on my machine
sample_input = get_list_of_strings("sample_input_puzzle_4.txt")
sample_p1, sample_p2 = solve(sample_input)
print(f"Part 1 answer for sample input: {sample_p1}")
print(f"Part 2 answer for sample input: {sample_p2}")

input = get_list_of_strings("input_puzzle_4.txt")
p1, p2 = solve(input)
print(f"Part 1 final answer: {p1}")
print(f"Part 2 final answer: {p2}")