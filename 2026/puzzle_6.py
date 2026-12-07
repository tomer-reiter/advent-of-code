from util import *

def create_grid(G):
    grid = []
    corner = min(G.keys(), key=lambda l: len(G[l]))
    current = G[corner][0]
    top_row, visited = [corner, current], {corner, current}
    while len(G[current]) != 2:
        for neighbor in G[current]:
            if neighbor not in visited and len(G[neighbor]) < 4:
                top_row.append(neighbor), visited.add(neighbor)
                current = neighbor
    grid.append(top_row)
    while(True):
        row = []
        for i in range(len(top_row)):
            for neighbor in G[grid[-1][i]]:
                if neighbor not in visited:
                    row.append(neighbor), visited.add(neighbor)
        grid.append(row)
        if len(G[row[0]]) == 2:
            return grid
    

# input_list: list[str]
def solve(input_list):
    light_graph = {}
    for line in input_list:
        light, neighbors = line.split("-")
        for neighbor in neighbors.split(","):
            light_graph[light] = light_graph.get(light, []) + [neighbor]
            light_graph[neighbor] = light_graph.get(neighbor, []) + [light]
    light_grid = create_grid(light_graph)
    middle_r, middle_c = len(light_grid) // 2, len(light_grid[0]) // 2
    return light_grid[middle_r][middle_c], None


# I solved part 2 on pencil and paper today
sample_input = get_list_of_strings("sample_input_puzzle_6.txt")
sample_p1, sample_p2 = solve(sample_input)
print(f"Part 1 answer for sample input: {sample_p1}")
print(f"Part 2 answer for sample input: {sample_p2}")

input = get_list_of_strings("input_puzzle_6.txt")
p1, p2 = solve(input)
print(f"Part 1 final answer: {p1}")
print(f"Part 2 final answer: {p2}")