NAME = "Nikhil M"
USN = "1BM24CS186"
print(f"Name: {NAME} | USN: {USN}\n")

# FOL resolution refutation.
# Literal  = (negated, predicate, args)   Clause = frozenset of literals
# Variables start with '?'

def is_var(t):
    return isinstance(t, str) and t.startswith("?")

def subst(t, s):
    if is_var(t):
        return subst(s[t], s) if t in s else t
    if isinstance(t, tuple):
        return tuple(subst(a, s) for a in t)
    return t

def unify(x, y, s):
    if s is None:
        return None
    x, y = subst(x, s), subst(y, s)
    if x == y:
        return s
    if is_var(x):
        return {**s, x: y}
    if is_var(y):
        return {**s, y: x}
    if isinstance(x, tuple) and isinstance(y, tuple) and len(x) == len(y):
        for a, b in zip(x, y):
            s = unify(a, b, s)
            if s is None:
                return None
        return s
    return None

def L(pred, *args, neg=False):
    return (neg, pred, tuple(args))

def lit_str(l):
    return ("~" if l[0] else "") + f"{l[1]}({', '.join(l[2])})"

def clause_str(c):
    return "{ " + " v ".join(sorted(lit_str(l) for l in c)) + " }" if c else "{ } (empty clause)"

counter = [0]
def rename(clause):
    counter[0] += 1
    return frozenset((n, p, tuple(a + f"_{counter[0]}" if is_var(a) else a for a in args)) for n, p, args in clause)

def resolve(c1, c2):
    out = []
    c1, c2 = rename(c1), rename(c2)
    for l1 in c1:
        for l2 in c2:
            if l1[0] != l2[0] and l1[1] == l2[1]:
                s = unify(l1[2], l2[2], {})
                if s is not None:
                    new = frozenset((n, p, tuple(subst(a, s) for a in args))
                                    for n, p, args in (c1 | c2) if (n, p, args) not in (l1, l2))
                    out.append(new)
    return out

def canon(c):
    """Canonical form (rename variables in order) so duplicate clauses are detected."""
    names, res = {}, []
    for n, p, args in sorted(c, key=str):
        res.append((n, p, tuple(names.setdefault(a, f"?v{len(names)}") if is_var(a) else a for a in args)))
    return frozenset(res)

# ----- Knowledge base (already converted to CNF) -----
# 1. John likes all kinds of food.            food(x) -> likes(John, x)
# 2. Apples and vegetables are food.
# 3. Anything anyone eats and is not killed is food.
# 4. Anil eats peanuts and is still alive.
# 5. Harry eats everything that Anil eats.
# 6. Anyone who is not killed is alive.       7. Anyone alive is not killed.
# Prove: John likes peanuts.
kb = [
    frozenset({L("Food", "?x", neg=True), L("Likes", "John", "?x")}),
    frozenset({L("Food", "Apple")}),
    frozenset({L("Food", "Vegetables")}),
    frozenset({L("Eats", "?x", "?y", neg=True), L("Killed", "?x"), L("Food", "?y")}),
    frozenset({L("Eats", "Anil", "Peanuts")}),
    frozenset({L("Alive", "Anil")}),
    frozenset({L("Eats", "Anil", "?x", neg=True), L("Eats", "Harry", "?x")}),
    frozenset({L("Killed", "?x"), L("Alive", "?x")}),
    frozenset({L("Alive", "?x", neg=True), L("Killed", "?x", neg=True)}),
]
negated_goal = frozenset({L("Likes", "John", "Peanuts", neg=True)})

print("Clauses in CNF:")
clauses = []
parents = {}
for c in kb:
    clauses.append(c)
    print(f"  C{len(clauses)}: {clause_str(c)}")
print("\nNegated goal (assumed true for refutation):")
clauses.append(negated_goal)
print(f"  C{len(clauses)}: {clause_str(negated_goal)}\n")

seen = {canon(c) for c in clauses}
index_of = {canon(c): i + 1 for i, c in enumerate(clauses)}
empty_found = None
i = 0
while empty_found is None and i < len(clauses):
    j = 0
    while j < i and empty_found is None:
        for r in resolve(clauses[i], clauses[j]):
            key = canon(r)
            if key in seen:
                continue
            seen.add(key)
            clauses.append(r)
            n = len(clauses)
            parents[n] = (i + 1, j + 1)
            if not r:
                empty_found = n
                break
        j += 1
    i += 1

def used(n, acc):
    if n in parents and n not in acc:
        acc.add(n)
        for p in parents[n]:
            used(p, acc)
    return acc

if empty_found:
    steps = sorted(used(empty_found, set()))
    print("Resolution steps (only the ones that lead to the empty clause):")
    for n in steps:
        a, b = parents[n]
        print(f"  C{n}: resolve C{a} and C{b}  ->  {clause_str(clauses[n - 1])}")
    print("\nEmpty clause derived: the negated goal contradicts the knowledge base.")
    print("Hence the query 'John likes peanuts' is PROVED.")
else:
    print("Empty clause could not be derived; query not proved.")
