NAME = "Nikhil M"
USN = "1BM24CS186"
print(f"Name: {NAME} | USN: {USN}\n")

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
START = (1, 2, 3, 4, 0, 6, 7, 5, 8)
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

def show(s):
    for r in range(3):
        print(" ".join(str(v) if v else "_" for v in s[3*r:3*r+3]))
    print()

def dfs(start, goal, limit):
    """Depth-first search (depth limited so that it terminates quickly)."""
    stack = [(start, [], 0)]
    visited = {start: 0}
    explored = 0
    while stack:
        state, path, depth = stack.pop()
        explored += 1
        if state == goal:
            return path, explored
        if depth == limit:
            continue
        for name, nxt in reversed(list(neighbours(state))):
            if nxt not in visited or visited[nxt] > depth + 1:
                visited[nxt] = depth + 1
                stack.append((nxt, path + [(name, nxt)], depth + 1))
    return None, explored

DEPTH_LIMIT = 10
print("Start state:")
show(START)
print("Goal state:")
show(GOAL)
path, explored = dfs(START, GOAL, DEPTH_LIMIT)
if path is None:
    print("No solution within depth limit")
else:
    state_no = 0
    print(f"Solution found using DFS (depth limit = {DEPTH_LIMIT})")
    for name, s in path:
        state_no += 1
        print(f"Move {state_no}: {name}")
        show(s)
    print(f"Number of moves        : {len(path)}")
    print(f"Number of states explored: {explored}")
