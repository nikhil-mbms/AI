NAME = "Nikhil M"
USN = "1BM24CS186"
print(f"Name: {NAME} | USN: {USN}\n")

# Forward chaining over first-order definite clauses.
# Variables start with '?'. Atoms are tuples: (Predicate, arg1, arg2, ...)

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

def fmt(a):
    return f"{a[0]}({', '.join(a[1:])})"

# Knowledge base
# "It is a crime for an American to sell weapons to hostile nations.
#  Nono, an enemy of America, has some missiles, and all of its missiles were sold to it by Colonel West,
#  who is American."
facts = [
    ("American", "West"),
    ("Enemy", "Nono", "America"),
    ("Owns", "Nono", "M1"),
    ("Missile", "M1"),
]
rules = [  # (premises, conclusion)
    ([("American", "?x"), ("Weapon", "?y"), ("Sells", "?x", "?y", "?z"), ("Hostile", "?z")], ("Criminal", "?x")),
    ([("Missile", "?x"), ("Owns", "Nono", "?x")], ("Sells", "West", "?x", "Nono")),
    ([("Missile", "?x")], ("Weapon", "?x")),
    ([("Enemy", "?x", "America")], ("Hostile", "?x")),
]
query = ("Criminal", "West")

print("Knowledge base facts:")
for f in facts:
    print("  ", fmt(f))
print("\nRules:")
for p, c in rules:
    print("  ", " ^ ".join(fmt(a) for a in p), "=>", fmt(c))
print(f"\nQuery: {fmt(query)}\n")

def match_all(premises, kb, s):
    """Yield every substitution that satisfies all the premises against the facts in kb."""
    if not premises:
        yield s
        return
    for fact in kb:
        s2 = unify(premises[0], fact, s)
        if s2 is not None:
            yield from match_all(premises[1:], kb, s2)

kb = list(facts)
iteration = 0
proved = query in kb
while not proved:
    iteration += 1
    new_facts = []
    for premises, conclusion in rules:
        for s in match_all(premises, kb, {}):
            c = subst(conclusion, s)
            if c not in kb and c not in new_facts:
                new_facts.append(c)
                print(f"Iteration {iteration}: derived {fmt(c)}   using  "
                      + " ^ ".join(fmt(subst(p, s)) for p in premises))
    if not new_facts:
        break
    kb.extend(new_facts)
    proved = query in kb

print()
print(f"Result: {fmt(query)} is {'PROVED (entailed by the knowledge base)' if proved else 'NOT provable'}.")
