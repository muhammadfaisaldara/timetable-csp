from local_search import cost

def show(prob, assign):
    for dept in sorted({c[0] for c in prob.classes}):
        cell = {}                                       
        for v, s in assign.items():
            d, subject, teacher, _ = prob.classes[v]
            if d == dept:
                cell[prob.slots[s]] = f"{subject} ({teacher})"
        print(f"\n{dept} Timetable")
        print(f"{'Day':<10}| " + " | ".join(f"{t:<24}" for t in prob.times))
        for day in prob.days:
            row = [cell.get((day, t), "-") for t in prob.times]
            print(f"{day:<10}| " + " | ".join(f"{x:<24}" for x in row))
    print("\nClash check:", "OK, no rule is broken" if cost(prob, assign) == 0 else "RULES BROKEN")