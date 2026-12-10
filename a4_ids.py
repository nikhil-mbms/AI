NAME = "Nikhil M"
USN = "1BM24CS186"
print(f"Name: {NAME} | USN: {USN}\n")

START = (2, 8, 3, 1, 6, 4, 7, 0, 5)
GOAL = (1, 2, 3, 8, 0, 4, 7, 6, 5)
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

def depth_limited(state, goal, limit, path, on_path, counter):
    counter[0] += 1
    if state == goal:
        return path
    if limit == 0:
        return None
    for name, nxt in neighbours(state):
        if nxt in on_path:
            continue
        on_path.add(nxt)
        res = depth_limited(nxt, goal, limit - 1, path + [(name, nxt)], on_path, counter)
        on_path.discard(nxt)
        if res is not None:
            return res
    return None

def iterative_deepening(start, goal, max_depth=30):
    total = [0]
    for limit in range(max_depth + 1):
        count = [0]
        res = depth_limited(start, goal, limit, [], {start}, count)
        total[0] += count[0]
        print(f"Depth limit {limit:2d}: nodes visited = {count[0]:6d} -> {'GOAL FOUND' if res is not None else 'no solution'}")
        if res is not None:
            return res, total[0]
    return None, total[0]

print("Start state:")
show(START)
print("Goal state:")
show(GOAL)
path, total = iterative_deepening(START, GOAL)
print()
for i, (name, s) in enumerate(path, 1):
    print(f"Move {i}: {name}")
    show(s)
print(f"Solution depth                 : {len(path)}")
print(f"Total nodes visited (all depths): {total}")
