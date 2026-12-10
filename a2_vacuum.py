NAME = "Nikhil M"
USN = "1BM24CS186"
print(f"Name: {NAME} | USN: {USN}\n")

# Simple reflex vacuum cleaner agent in a two-room world (A and B)
def reflex_vacuum_agent(location, status):
    if status == "Dirty":
        return "Suck"
    return "Right" if location == "A" else "Left"

def run(env, location, steps=6):
    print(f"Initial state : location = {location}, A = {env['A']}, B = {env['B']}")
    cost = 0
    for step in range(1, steps + 1):
        percept = (location, env[location])
        action = reflex_vacuum_agent(*percept)
        if action == "Suck":
            env[location] = "Clean"
        else:
            location = "B" if action == "Right" else "A"
        cost += 1
        print(f"Step {step}: percept = {str(percept):<15} action = {action:<5} -> "
              f"location = {location}, A = {env['A']}, B = {env['B']}")
        if env["A"] == "Clean" and env["B"] == "Clean":
            print(f"Both rooms are clean. Total actions taken = {cost}\n")
            return
    print()

for start_loc, a, b in [("A", "Dirty", "Dirty"), ("B", "Dirty", "Clean"), ("A", "Clean", "Dirty")]:
    run({"A": a, "B": b}, start_loc)
