from collections import Counter

with open("input.txt", "r") as file: 
    input = file.readline().strip()

waypoints = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}

lets = "roygbv"
def part1(path): 
    offset = 0
    for let in path: 
        idx = lets.index(let)
        offset += 1
        while offset % 6 != idx: 
            offset += 1
    return offset

def compute_distance(path):
    to = 1
    fr = 0
    steps = 0
    while to < len(path):
        to_idx = waypoints[path[to]]
        fr_idx = waypoints[path[fr]]
        if to_idx < fr_idx: 
            steps += ((5 - fr_idx) + (to_idx + 1))
        elif to_idx > fr_idx: 
            steps += (to_idx - fr_idx)
        else: 
            steps += 6
        to, fr = to + 1, fr + 1

    # Add first step from red
    first_step = waypoints[path[0]] - 0
    steps = steps + (first_step if first_step > 0 else 6)
    return steps

def rearrange(path): 
    way_counts = Counter(path)
    optimized_order = "rvbgyo"
    optimized_waypoints = ""

    for waypoint in optimized_order: 
        while way_counts[waypoint] > 0:
            optimized_waypoints += waypoint
            way_counts[waypoint] -= 1
    return optimized_waypoints

print("Part 1: ", compute_distance(input))
print("Part 2: ", compute_distance(rearrange(input)))
