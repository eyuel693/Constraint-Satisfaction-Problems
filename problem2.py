
from backtrack_simple import backtrack_simple
from backtrack_mcv_lcv import backtrack_heuristic
from backtrack_forward_check import backtrack_forward
from backtrack_mve import backtrack_mve
import time


exams = ['CS401','CS402','CS403','CS404','CS405']
domains = {
    'CS401': ['1M','2M','3M','4M'],
    'CS402': ['1M','2M','3M','4M'],
    'CS403': ['1M','1S','3M','3S'],
    'CS404': ['1M','2M','3M','4M'],
    'CS405': ['4M','4S'],
}


def day_of(slot):
    return int(slot[0])


def factor_f1_no_overlap(assign):
    group = ['CS401','CS402','CS404']
    used_days = [day_of(assign[e]) for e in group if e in assign]
    return 1 if len(used_days) == len(set(used_days)) else 0

def factor_f2_cs403_availability(assign):
    if 'CS403' in assign:
        day = day_of(assign['CS403'])
        return 1 if day in [1,3] else 0
    return 1

def factor_f3_cs405_availability(assign):
    """CS405 only on Day 4."""
    if 'CS405' in assign:
        day = day_of(assign['CS405'])
        return 1 if day == 4 else 0
    return 1

def factor_f4_large_course_room(assign):
    for e in ['CS401','CS402','CS404']:
        if e in assign and assign[e][-1] != 'M':
            return 0
    return 1

def factor_f5_separation_401_402(assign):
    if 'CS401' in assign and 'CS402' in assign:
        d1 = day_of(assign['CS401'])
        d2 = day_of(assign['CS402'])
        return 1 if abs(d1 - d2) >= 1 else 0
    return 1

def factor_f6_cs405_isolation(assign):
    if 'CS405' in assign:
        d405 = day_of(assign['CS405'])
        for e, slot in assign.items():
            if e != 'CS405' and day_of(slot) == d405:
                return 0
    return 1

factors = [
    factor_f1_no_overlap,
    factor_f2_cs403_availability,
    factor_f3_cs405_availability,
    factor_f4_large_course_room,
    factor_f5_separation_401_402,
    factor_f6_cs405_isolation
]


def is_valid(assign):
    return all(f(assign) for f in factors)


start = time.time()
solution_simple = backtrack_simple(exams, domains, factors)
end = time.time()
print("Simple Backtracking Exam Schedule:", solution_simple)
print("Time:", end-start)

start = time.time()
solution_heuristic = backtrack_heuristic(exams, domains, factors, is_valid)
end = time.time()
print("Heuristic Exam Schedule:", solution_heuristic)
print("Time:", end-start)


start = time.time()
solution_forward = backtrack_forward(exams, domains, factors)
end = time.time()
print("Forward Checking Exam Schedule:", solution_forward)
print("Time:", end-start)


start = time.time()
solution_mve = backtrack_mve(exams, domains, factors)
end = time.time()
print("MVE Exam Schedule:", solution_mve)
print("Time:", end-start)
