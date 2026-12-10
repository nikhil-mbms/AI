import random
import math

NAME = "Nikhil M"
USN = "1BM24CS186"
print(f"Name: {NAME} | USN: {USN}\n")

random.seed(186)
N = 8

def conflicts(state):
    c = 0
    for i in range(N):
        for j in range(i + 1, N):
            if state[i] == state[j] or abs(state[i] - state[j]) == j - i:
                c += 1
    return c

def show(state):
    for r in range(N):
        print(" ".join("Q" if state[c] == r else "." for c in range(N)))

def simulated_annealing(T0=10.0, cooling=0.995, T_min=1e-4):
    state = [random.randrange(N) for _ in range(N)]
    cost = conflicts(state)
    T, it = T0, 0
    print(f"Initial state = {state}, conflicts = {cost}")
    while T > T_min and cost > 0:
        it += 1
        nb = state[:]
        nb[random.randrange(N)] = random.randrange(N)       # move one queen
        new_cost = conflicts(nb)
        delta = new_cost - cost
        if delta < 0 or random.random() < math.exp(-delta / T):
            state, cost = nb, new_cost
        T *= cooling
        if it % 100 == 0:
            print(f"Iteration {it:4d} | T = {T:8.5f} | conflicts = {cost}")
    return state, cost, it

state, cost, iters = simulated_annealing()
print("\n--- Result ---")
print(f"Final state = {state}")
print(f"Conflicts   = {cost}")
print(f"Iterations  = {iters}\n")
show(state)
print("\nSolved: all 8 queens are safe." if cost == 0 else "\nNot solved: stopped in a local optimum.")
