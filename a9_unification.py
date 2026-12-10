NAME = "Nikhil M"
USN = "1BM24CS186"
print(f"Name: {NAME} | USN: {USN}\n")

# Terms: variables are lowercase strings starting with '?', constants are plain strings,
# compound terms / predicates are tuples: (functor, arg1, arg2, ...)

def is_var(t):
    return isinstance(t, str) and t.startswith("?")

def substitute(t, s):
    if is_var(t):
        return substitute(s[t], s) if t in s else t
    if isinstance(t, tuple):
        return (t[0],) + tuple(substitute(a, s) for a in t[1:])
    return t

def occurs(v, t, s):
    t = substitute(t, s)
    if v == t:
        return True
    return isinstance(t, tuple) and any(occurs(v, a, s) for a in t[1:])

def unify(x, y, s):
    if s is None:
        return None
    x, y = substitute(x, s), substitute(y, s)
    if x == y:
        return s
    if is_var(x):
        return None if occurs(x, y, s) else {**s, x: y}
    if is_var(y):
        return None if occurs(y, x, s) else {**s, y: x}
    if isinstance(x, tuple) and isinstance(y, tuple):
        if x[0] != y[0] or len(x) != len(y):
            return None
        for a, b in zip(x[1:], y[1:]):
            s = unify(a, b, s)
            if s is None:
                return None
        return s
    return None

def fmt(t):
    if isinstance(t, tuple):
        return f"{t[0]}({', '.join(fmt(a) for a in t[1:])})"
    return str(t)

tests = [
    (("Knows", "John", "?x"), ("Knows", "John", "Jane")),
    (("Knows", "John", "?x"), ("Knows", "?y", "Bill")),
    (("Knows", "John", "?x"), ("Knows", "?y", ("Mother", "?y"))),
    (("Knows", "John", "?x"), ("Knows", "?x", "Elizabeth")),
    (("P", "?x", ("f", "?x")), ("P", "a", "?y")),
    (("P", "?x", "?x"), ("P", ("f", "?y"), "?y")),
    (("Eats", "Anil", "?x"), ("Likes", "Anil", "Apple")),
]

for i, (a, b) in enumerate(tests, 1):
    print(f"Test {i}: unify  {fmt(a)}  and  {fmt(b)}")
    s = unify(a, b, {})
    if s is None:
        print("   Result: FAILURE (not unifiable)\n")
    else:
        sub = {k: fmt(substitute(v, s)) for k, v in s.items()}
        print(f"   Result: SUCCESS, substitution = {sub}")
        print(f"   Unified expression: {fmt(substitute(a, s))}\n")
