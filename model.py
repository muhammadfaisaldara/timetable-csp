class Problem:
    def __init__(self, departments, availability, days, times):
        self.days, self.times, self.T = days, times, len(times)
        self.slots = [(d, t) for d in days for t in times]    
        
        self.classes = [(dept, c["subject"], c["teacher"], k + 1)
                        for dept, subjects in departments.items()
                        for c in subjects for k in range(c["sessions"])]
        self.classes.sort(key=lambda c: (c[3], c[1]))        
        n = len(self.classes)
       
        self.domain = {v: [i for i, s in enumerate(self.slots) if s in availability[c[2]]]
                       for v, c in enumerate(self.classes)}
       
        self.slot_clash = {i: set() for i in range(n)}       
        self.same_subject = {i: set() for i in range(n)}     
        for i in range(n):
            for j in range(i + 1, n):
                di, si, ti, _ = self.classes[i]
                dj, sj, tj, _ = self.classes[j]
                if di == dj or ti == tj:                    
                    self.slot_clash[i].add(j); self.slot_clash[j].add(i)
                if di == dj and si == sj:                   
                    self.same_subject[i].add(j); self.same_subject[j].add(i)

    def day(self, slot):
        return slot // self.T          

    def time(self, slot):
        return slot % self.T           