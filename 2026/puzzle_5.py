from util import *
from itertools import product

def apply_button(n, b):
    if b == "oct":
        return int(oct(n)[2:])
    if b == "bksp":
        return n // 10
    if b[0] == "/":
        return n // int(b[1:])
    if b[0] == "*":
        return n * int(b[1:])
    if "-" in b:
        return int(str(n).replace(b[0], b[-1]))
    if b.isnumeric():
        return int(str(n) + b[0])

# input_list: list[str]
def solve(input_list):
    possible = {0}
    buttons = input_list[0].split("[")
    buttons = [b[:b.find("]")] for b in buttons if b != ""]
    for _ in range(3):
        newly_possible = set()
        for n, b in product(possible, buttons):
            newly_possible.add(apply_button(n, b))
        possible = newly_possible
    possible_2, to_process = {0}, {0}
    while(len(to_process) > 0):
        n = to_process.pop()
        for b in buttons:
            new_n = apply_button(n, b)
            if new_n >= 10000 or new_n in possible_2:
                continue
            possible_2.add(new_n)
            to_process.add(new_n)
    return sum(possible), sum(possible_2)

sample_input = get_list_of_strings("sample_input_puzzle_5.txt")
sample_p1, sample_p2 = solve(sample_input)
print(f"Part 1 answer for sample input: {sample_p1}")
print(f"Part 2 answer for sample input: {sample_p2}")

input = get_list_of_strings("input_puzzle_5.txt")
p1, p2 = solve(input)
print(f"Part 1 final answer: {p1}")
print(f"Part 2 final answer: {p2}")
