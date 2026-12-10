NAME = "Nikhil M"
USN = "1BM24CS186"
print(f"Name: {NAME} | USN: {USN}\n")

import math

# Game tree of depth 3 (binary). Leaf values (left to right):
leaves = [3, 5, 6, 9, 1, 2, 0, -1]
DEPTH = 3
pruned = []
visited_leaves = []

def alphabeta(depth, node, is_max, alpha, beta, label):
    if depth == DEPTH:
        visited_leaves.append(node)
        print(f"{'  ' * depth}Leaf {label}: value = {leaves[node]}")
        return leaves[node]
    kind = "MAX" if is_max else "MIN"
    print(f"{'  ' * depth}{kind} node {label}: alpha = {alpha}, beta = {beta}")
    best = -math.inf if is_max else math.inf
    for k in range(2):
        child = node * 2 + k
        child_label = label + str(k)
        val = alphabeta(depth + 1, child, not is_max, alpha, beta, child_label)
        if is_max:
            best = max(best, val)
            alpha = max(alpha, best)
        else:
            best = min(best, val)
            beta = min(beta, best)
        if beta <= alpha:
            if k == 0:
                pruned.append(label + "1")
                print(f"{'  ' * (depth + 1)}PRUNED: branch {label + '1'} (alpha = {alpha} >= beta = {beta})")
            break
    print(f"{'  ' * depth}{kind} node {label} returns {best}")
    return best

print("Leaf values:", leaves, "\n")
result = alphabeta(0, 0, True, -math.inf, math.inf, "R")
print(f"\nOptimal value at the root (MAX) = {result}")
print(f"Leaf nodes evaluated            = {len(visited_leaves)} of {len(leaves)}")
print(f"Pruned branches                 = {pruned}")
