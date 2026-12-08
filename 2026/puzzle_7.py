from util import *

from z3 import *

# This is my first time using Z3 and I hoped to avoid it with this problem but I did not see an
# obvious way around it. For my input, X was not solvable using simple substitions. I typically
# use SageMath but I was having issues with it for this problem. There may be a cleaner way in Z3
# to do this than splitting out by coordinate
# input_list: list[str]
def solve(input_list):
    s = Solver()
    for line in input_list:
        if "is at " in line:
            loc, coords = line.replace("is at ", " ").split()
            for i in range(2):
                s.add(Real(loc + str(i)) == int(coords.split(",")[i]))
        if "from" in line:
            loc1, d, loc2 = Real(line.split()[0]), line.split()[2], Real(line.split()[4])
            for i in range(2):
                s.add(loc1 == int(d.split(",")[i]) + loc2)
        if "between" in line:
            for i in range(2):
                loc1, loc2, loc3 = (
                    Real(line.split()[0] + str(i)),
                    Real(line.split()[3] + str(i)),
                    Real(line.split()[5] + str(i))
                )
                s.add(2 * loc1 == loc2 + loc3)
    s.check()
    m = s.model()
    return (m[Real("SHOVEL0")], m[Real("SHOVEL1")]), (m[Real("X0")], m[Real("X1")])

sample_input = get_list_of_strings("sample_input_puzzle_7.txt")
sample_p1, sample_p2 = solve(sample_input)
print(f"Part 1 answer for sample input: {sample_p1}")
print(f"Part 2 answer for sample input: {sample_p2}")

input = get_list_of_strings("input_puzzle_7.txt")
p1, p2 = solve(input)
print(f"Part 1 final answer: {p1}")
print(f"Part 2 final answer: {p2}")