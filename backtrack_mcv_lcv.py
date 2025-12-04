from copy import deepcopy

def lcv_order(var, variables, domains, assign, is_valid):
    value_constraints = []
    for value in domains[var]:
        assign[var] = value
        constraint_count = 0
        for other_var in variables:
            if other_var not in assign:
                for other_val in domains[other_var]:
                    assign[other_var] = other_val
                    if not is_valid(assign):
                        constraint_count += 1
                assign.pop(other_var, None)
        assign.pop(var, None)
        value_constraints.append((value, constraint_count))
    return [v for v, _ in sorted(value_constraints, key=lambda x: x[1])]


def backtrack_heuristic(variables, domains, factors, is_valid, assign=None):
    if assign is None:
        assign = {}

    if len(assign) == len(variables):
        return assign

    unassigned = [v for v in variables if v not in assign]
    Xi = min(unassigned, key=lambda v: len(domains[v]))

    for v in lcv_order(Xi, variables, domains, assign, is_valid):
        f = 1
        for factor in factors:
            f *= factor({**assign, Xi: v})
        if f == 0:
            continue

        new_domains = deepcopy(domains)
        result = backtrack_heuristic(variables, new_domains, factors, is_valid, {**assign, Xi: v})
        if result:
            return result
    return None
