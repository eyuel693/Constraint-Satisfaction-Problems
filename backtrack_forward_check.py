from copy import deepcopy

def forward_check(domains, Xi, v, factors, assign):
    new_domains = deepcopy(domains)
    assign_temp = {**assign, Xi: v}

    for Xj in new_domains:
        if Xj in assign_temp:
            continue

        valid_values = []
        for vj in new_domains[Xj]:
            test_assign = {**assign_temp, Xj: vj}

            # Compute factor product
            f = 1
            for factor in factors:
                f *= factor(test_assign)

            if f != 0:
                valid_values.append(vj)

        if not valid_values:
            return None  # No valid values → prune
        new_domains[Xj] = valid_values

    return new_domains


def backtrack_forward(variables, domains, factors, assign=None):
    if assign is None:
        assign = {}

    # If assignment complete
    if len(assign) == len(variables):
        return assign

    # Choose first unassigned variable
    unassigned = [v for v in variables if v not in assign]
    Xi = unassigned[0]

    for v in domains[Xi]:
        # Compute factor product
        f = 1
        for factor in factors:
            f *= factor({**assign, Xi: v})
        if f == 0:
            continue  # Prune invalid

        # Forward check domains
        new_domains = forward_check(domains, Xi, v, factors, assign)
        if new_domains is None:
            continue

        # Recurse
        result = backtrack_forward(variables, new_domains, factors, {**assign, Xi: v})
        if result:
            return result

    return None
