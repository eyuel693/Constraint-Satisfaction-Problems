from copy import deepcopy

def backtrack_simple(variables, domains, factors, assign=None):
    if assign is None:
        assign = {}

    if len(assign) == len(variables):
        return assign

    unassigned = [v for v in variables if v not in assign]
    Xi = unassigned[0]

    for v in domains[Xi]:

        f = 1
        for factor in factors:
            f *= factor({**assign, Xi: v})
        if f == 0:
            continue

        new_domains = deepcopy(domains)
        result = backtrack_simple(variables, new_domains, factors, {**assign, Xi: v})
        if result:
            return result
    return None
