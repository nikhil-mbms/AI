import random

NAME = "Nikhil M"
USN = "1BM24CS186"
print(f"Name: {NAME} | USN: {USN}\n")

random.seed(186)
N = 8

def conflicts(state):
    """Number of attacking pairs of queens. state[col] = row of the queen in that column."""
    c = 0
    for i in range(N):
        for j in range(i + 1, N):
            if state[i] == state[j] or abs(state[i] - state[j]) == j - i:
                c += 1
    return c

def show(state):
    for r in range(N):
        print(" ".join("Q" if state[c] == r else "." for c in range(N)))

def hill_climb(state):
    steps = 0
    while True:
        cur = conflicts(state)
        if cur == 0:
            return state, steps, True
        best, best_state = cur, None
        for col in range(N):
            for row in range(N):
                if row != state[col]:
                    nb = state[:]
                    nb[col] = row
                    c = conflicts(nb)
                    if c < best:
                        best, best_state = c, nb
        if best_state is None:           # stuck at a local maximum / plateau
            return state, steps, False
        state = best_state
        steps += 1
        print(f"   step {steps}: conflicts = {best}")

restarts = 0
while True:
    restarts += 1
    start = [random.randrange(N) for _ in range(N)]
    print(f"Attempt {restarts}: initial state = {start}, conflicts = {conflicts(start)}")
    final, steps, solved = hill_climb(start)
    if solved:
        break
    print(f"   stuck at local optimum with {conflicts(final)} conflicts -> random restart")

print("\n--- Solution ---")
print(f"State (row of queen in each column): {final}")
print(f"Conflicts = {conflicts(final)}, steps in last climb = {steps}, attempts = {restarts}\n")
show(final)
