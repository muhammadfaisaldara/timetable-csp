from input_data import DEPARTMENTS, TEACHER_AVAILABILITY, DAYS, TIME_SLOTS
from model import Problem
from csp import solve
from local_search import hill_climb
from show import show

prob = Problem(DEPARTMENTS, TEACHER_AVAILABILITY, DAYS, TIME_SLOTS)
print(f"{len(prob.classes)} classes to place in {len(prob.slots)} slots "
      f"({len(prob.days)} days x {prob.T} times)\n")

methods = [("Plain backtracking", dict()),
           ("Backtracking + forward checking", dict(fc=True)),
           ("Backtracking + forward checking + MRV", dict(fc=True, mrv=True))]
for label, kw in methods:
    sol, tries, status = solve(prob, **kw)
    print(f"{label}: {status} after {tries} tries")

hc, steps, status = hill_climb(prob, restarts=10)
print(f"Hill climbing: {status} after {steps} improvement steps")


sol, tries, status = solve(prob, fc=True, mrv=True, spread=True)
show(prob, sol)