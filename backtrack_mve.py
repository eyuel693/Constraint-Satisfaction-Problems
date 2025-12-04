from copy import deepcopy

def count_eliminations(var, value, variables, domains, factors, assign):
    """
    Count how many values this assignment eliminates from other variables.
    """
    eliminations = 0
    assign_temp = {**assign, var: value}

    for other_var in variables:
        if other_var in assign_temp:
            continue

        for other_val in domains[other_var]:
            test_assign = {**assign_temp, other_var: other_val}

            # Factor product: if invalid → eliminated
            f = 1
            for factor in factors:
                f *= factor(test_assign)

            if f == 0:
                eliminations += 1

    return eliminations


def max_value_elimination_order(var, variables, domains, factors, assign):
    scores = []

    for value in domains[var]:
        elim = count_eliminations(var, value, variables, domains, factors, assign)
        scores.append((value, elim))

    # Sort values by MOST eliminations
    scores.sort(key=lambda x: -x[1])

    return [v for v, _ in scores]



def backtrack_mve(variables, domains, factors, assign=None):
    if assign is None:
        assign = {}

    # Goal test
    if len(assign) == len(variables):
        return assign

    # Pick first unassigned variable (simple)
    unassigned = [v for v in variables if v not in assign]
    Xi = unassigned[0]

    # ORDER VALUES BY MAX VALUE ELIMINATION
    ordered_values = max_value_elimination_order(Xi, variables, domains, factors, assign)

    # Try each value
    for v in ordered_values:

        # Factor product
        f = 1
        for factor in factors:
            f *= factor({**assign, Xi: v})

        if f == 0:
            continue

        # Recursive solve
        new_domains = deepcopy(domains)
        result = backtrack_mve(variables, new_domains, factors, {**assign, Xi: v})

        if result:
            return result

    return None
