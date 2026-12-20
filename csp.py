class _Limit(Exception):
    pass

def solve(prob, fc=False, mrv=False, lcv=False, spread=False, limit=50000):
    
    n = len(prob.classes)
    tries = [0]

    def legal(v, assign, dom):
        
        out = []
        for s in dom[v]:
            if any(assign.get(u) == s for u in prob.slot_clash[v]):
                continue                                   # same-slot clash
            if any(u in assign and (prob.day(assign[u]) == prob.day(s) or
                                    prob.time(assign[u]) == prob.time(s))
                   for u in prob.same_subject[v]):
                continue                                   
            out.append(s)
        return out

    def rec(assign, dom):
        if len(assign) == n:
            return dict(assign)
        todo = [v for v in range(n) if v not in assign]
        if mrv:  
            left = (lambda v: len(dom[v])) if fc else (lambda v: len(legal(v, assign, dom)))
            var = min(todo, key=lambda v: (left(v), -len(prob.slot_clash[v])))
        else:
            var = todo[0]
        vals = legal(var, assign, dom)
        if lcv:   
            vals.sort(key=lambda s: sum(s in dom[u] for u in prob.slot_clash[var] if u not in assign))
        if spread:   
            dept = prob.classes[var][0]
            load = lambda s: sum(prob.classes[u][0] == dept and prob.day(x) == prob.day(s)
                                 for u, x in assign.items())
            vals.sort(key=lambda s: (load(s), s))
        for s in vals:
            tries[0] += 1
            if tries[0] > limit:
                raise _Limit
            assign[var] = s
            new, ok = dom, True
            if fc:   
                new = {v: list(d) for v, d in dom.items()}
                for u in prob.slot_clash[var]:
                    if u not in assign and s in new[u]:
                        new[u].remove(s)
                        if not new[u]:
                            ok = False; break
                for u in prob.same_subject[var]:
                    if ok and u not in assign:
                        new[u] = [x for x in new[u]
                                  if prob.day(x) != prob.day(s) and prob.time(x) != prob.time(s)]
                        if not new[u]:
                            ok = False
            if ok:                                         
                result = rec(assign, new)
                if result:
                    return result
            del assign[var]                                
        return None

    try:
        sol = rec({}, {v: list(prob.domain[v]) for v in range(n)})   
    except _Limit:
        return None, tries[0], "limit"
    return sol, tries[0], "solved" if sol else "unsolvable"