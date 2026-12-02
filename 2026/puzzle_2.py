from util import *

RAINBOW = "roygbv"

def r_dist(c1, c2):
    return (RAINBOW.index(c2) - RAINBOW.index(c1)) % 6 if c1 != c2 else 6

def total_dist(prog):
    return sum([r_dist(prog[i], prog[i + 1]) for i in range(len(prog) - 1)])

# input_list: list[str]
def solve(input_list):
    # Pad with starting position
    program = "r" + input_list[0]
    program_p2 = "".join(sorted(program, key=lambda s: "rvbgyo".index(s)))
    return total_dist(program), total_dist(program_p2)

sample_input = get_list_of_strings("sample_input_puzzle_2.txt")
sample_p1, sample_p2 = solve(sample_input)
print(f"Part 1 answer for sample input: {sample_p1}")
print(f"Part 2 answer for sample input: {sample_p2}")

input = get_list_of_strings("input_puzzle_2.txt")
p1, p2 = solve(input)
print(f"Part 1 final answer: {p1}")
print(f"Part 2 final answer: {p2}")