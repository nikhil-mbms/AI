from itertools import product

NAME = "Nikhil M"
USN = "1BM24CS186"
print(f"Name: {NAME} | USN: {USN}\n")

# Propositional symbols
symbols = ["A", "B", "C"]

# Knowledge base: (A or C) and (B or not C)
def KB(m):
    return (m["A"] or m["C"]) and (m["B"] or not m["C"])

def tt_entails(kb, query):
    """Truth-table enumeration: KB entails query iff query is true in every model where KB is true."""
    print(f"{'A':<7}{'B':<7}{'C':<7}{'KB':<7}{'Query':<7}")
    print("-" * 35)
    entails = True
    for values in product([False, True], repeat=len(symbols)):
        m = dict(zip(symbols, values))
        k, q = kb(m), query(m)
        print(f"{str(m['A']):<7}{str(m['B']):<7}{str(m['C']):<7}{str(k):<7}{str(q):<7}")
        if k and not q:
            entails = False
    return entails

print("Knowledge base : (A v C) ^ (B v ~C)")
print("Query 1        : A v B\n")
r1 = tt_entails(KB, lambda m: m["A"] or m["B"])
print(f"\nDoes KB entail (A v B)? -> {r1}\n")

print("=" * 35)
print("Query 2        : A ^ B\n")
r2 = tt_entails(KB, lambda m: m["A"] and m["B"])
print(f"\nDoes KB entail (A ^ B)? -> {r2}")
