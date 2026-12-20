import random

def var_cost(prob, v, s, assign):
    
    c = sum(assign[u] == s for u in prob.slot_clash[v])
    c += sum(prob.day(assign[u]) == prob.day(s) or prob.time(assign[u]) == prob.time(s)
             for u in prob.same_subject[v])
    return c

def cost(prob, assign):
    
    return sum(var_cost(prob, v, assign[v], assign) for v in assign) // 2

def hill_climb(prob, restarts=5, max_steps=500, seed=0):
    
    rng = random.Random(seed)
    steps = 0
    if any(not prob.domain[v] for v in prob.domain):       # a teacher has no free slot
        return None, 0, "stuck"
    for _ in range(restarts):
        assign = {v: rng.choice(prob.domain[v]) for v in prob.domain}   # random start
        for _ in range(max_steps):
            best, best_gain = None, 0
            for v in assign:                    # try moving each class to each allowed slot
                old = var_cost(prob, v, assign[v], assign)
                for s in prob.domain[v]:
                    if s != assign[v]:
                        gain = old - var_cost(prob, v, s, assign)
                        if gain > best_gain:
                            best, best_gain = (v, s), gain
            if best is None:                    # no move helps: stuck
                break
            assign[best[0]] = best[1]
            steps += 1
        if cost(prob, assign) == 0:
            return assign, steps, "solved"
    return None, steps, "stuck"