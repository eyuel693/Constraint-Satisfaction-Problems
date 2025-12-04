from backtrack_simple import backtrack_simple
from backtrack_mcv_lcv import backtrack_heuristic
from backtrack_forward_check import backtrack_forward
from backtrack_mve import backtrack_mve
import time

variables = ['S1', 'S2', 'S3', 'S4']
domains = {
    'S1': ['A', 'B', 'C'],
    'S2': ['A', 'B', 'C'],
    'S3': ['C'],         
    'S4': ['A', 'B'],    
}


def factor_s1_s2(assign):

    if 'S1' in assign and 'S2' in assign:
        return 1 if assign['S1'] != assign['S2'] else 0
    return 1

def factor_s3(assign):
   
    if 'S3' in assign:
        return 1 if assign['S3'] == 'C' else 0
    return 1

def factor_s4(assign):
    if 'S4' in assign:
        return 1 if assign['S4'] in ['A', 'B'] else 0
    return 1

def factor_capacity(assign):
    counts = {'A': 0, 'B': 0, 'C': 0}
    for room in assign.values():
        counts[room] += 1
        if counts[room] > 2:
            return 0
    return 1

factors = [factor_capacity, factor_s1_s2, factor_s3, factor_s4]


def is_valid(assign):
    # Unary constraints
    if 'S3' in assign and not factor_s3(assign):
        return False
    if 'S4' in assign and not factor_s4(assign):
        return False

    # Binary constraints
    if 'S1' in assign and 'S2' in assign and not factor_s1_s2(assign):
        return False

    # Global factor
    if not factor_capacity(assign):
        return False

    return True

# -----------------------------
# RUN ALL SOLVERS
# -----------------------------

# --- Simple Backtracking ---
start = time.time()
solution_simple = backtrack_simple(variables, domains, factors)
end = time.time()
print("Simple Backtracking Solution:", solution_simple)
print("Time:", end-start)

# --- Heuristic Backtracking (MCV + LCV) ---
start = time.time()
solution_heuristic = backtrack_heuristic(variables, domains, factors, is_valid)
end = time.time()
print("Heuristic Solution:", solution_heuristic)
print("Time:", end-start)

# --- Forward Checking ---
start = time.time()
solution_forward = backtrack_forward(variables, domains, factors)
end = time.time()
print("Forward Checking Solution:", solution_forward)
print("Time:", end-start)

# --- Max-Variable Elimination (MVE) ---
start = time.time()
solution_mve = backtrack_mve(variables, domains, factors)
end = time.time()
print("MVE Solution:", solution_mve)
print("Time:", end-start)
