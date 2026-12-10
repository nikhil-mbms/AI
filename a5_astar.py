import heapq

NAME = "Nikhil M"
USN = "1BM24CS186"
print(f"Name: {NAME} | USN: {USN}\n")

GOAL = (1, 2, 3, 8, 0, 4, 7, 6, 5)
START = (2, 8, 3, 1, 6, 4, 7, 0, 5)
MOVES = {"Up": -3, "Down": 3, "Left": -1, "Right": 1}

def neighbours(state):
    z = state.index(0)
    for name, d in MOVES.items():
        n = z + d
        if (name == "Left" and z % 3 == 0) or (name == "Right" and z % 3 == 2):
            continue
        if 0 <= n < 9:
            s = list(state)
            s[z], s[n] = s[n], s[z]
            yield name, tuple(s)

def manhattan(state):
    d = 0
    for i, v in enumerate(state):
        if v:
            g = GOAL.index(v)
            d += abs(i // 3 - g // 3) + abs(i % 3 - g % 3)
    return d

def show(s):
    for r in range(3):
        print(" ".join(str(v) if v else "_" for v in s[3*r:3*r+3]))

def astar(start):
    counter = 0
    open_list = [(manhattan(start), 0, counter, start, [])]
    best_g = {start: 0}
    expanded = 0
    while open_list:
        f, g, _, state, path = heapq.heappop(open_list)
        if g > best_g.get(state, float("inf")):
            continue
        expanded += 1
        if state == GOAL:
            return path, expanded
        for name, nxt in neighbours(state):
            ng = g + 1
            if ng < best_g.get(nxt, float("inf")):
                best_g[nxt] = ng
                counter += 1
                heapq.heappush(open_list, (ng + manhattan(nxt), ng, counter, nxt, path + [(name, nxt)]))
    return None, expanded

print("Start state:")
show(START)
print("\nGoal state:")
show(GOAL)
print(f"\nHeuristic: Manhattan distance, h(start) = {manhattan(START)}\n")
path, expanded = astar(START)
for i, (name, s) in enumerate(path, 1):
    g = i
    h = manhattan(s)
    print(f"Move {i}: {name}   g = {g}, h = {h}, f = g + h = {g + h}")
    show(s)
    print()
print(f"Path cost (number of moves): {len(path)}")
print(f"Nodes expanded             : {expanded}")
