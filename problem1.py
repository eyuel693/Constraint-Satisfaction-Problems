# sculptures_csp.py
from backtrack_simple import backtrack_simple
from backtrack_mcv_lcv import backtrack_heuristic
from backtrack_forward_check import backtrack_forward
from backtrack_mve import backtrack_mve
import time

# --- Variables & Domains ---
variables = ['S1', 'S2', 'S3', 'S4']
domains = {
    'S1': ['A', 'B', 'C'],
    'S2': ['A', 'B', 'C'],
    'S3': ['C'],
    'S4': ['A', 'B'],
}

def f_s1_s2(s1, s2):
    return s1 != s2

def f_s3(s3):
    return s3 == 'C'

def f_s4(s4):
    return s4 in ['A', 'B']

def factor1_capacity(assignment):
    counts = {'A': 0, 'B': 0, 'C': 0}
    for room in assignment.values():
        counts[room] += 1
        if counts[room] > 2:
            return 0
    return 1

factors = [factor1_capacity]

# --- Unary & Binary constraints ---
binary_constraints = [('S1','S2',f_s1_s2)]
unary_constraints = {'S3':f_s3,'S4':f_s4}

def is_valid(assign):
    for var in assign:
        if var in unary_constraints and not unary_constraints[var](assign[var]):
            return False
    for x,y,func in binary_constraints:
        if x in assign and y in assign and not func(assign[x],assign[y]):
            return False
    if factor1_capacity(assign)==0:
        return False
    return True

# --- Run Solvers ---
start1 = time.time()
solution_simple = backtrack_simple(variables, domains, factors)
end1 = time.time()
print("Simple Backtracking Solution:", solution_simple)
print("Time:", end1-start1)

start2 = time.time()
solution_heuristic = backtrack_heuristic(variables, domains, factors, is_valid)
end2 = time.time()
print("Heuristic Solution:", solution_heuristic)
print("Time:", end2-start2)

start3 = time.time()
solution_forward = backtrack_forward(variables, domains, factors)
end3 = time.time()
print("forward ", solution_forward)
print("Time:", end3-start3)

start4 = time.time()
solution = backtrack_mve(variables, domains, factors)
end4 = time.time()
print("MVE Solution:", solution)
print("Time:", end4-start4)
