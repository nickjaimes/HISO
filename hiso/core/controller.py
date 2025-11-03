from .scoring import violates, score

class HISOController:
    def __init__(self, adapters, constraints, weights, logger=print):
        self.a = adapters
        self.cons = constraints
        self.w = weights
        self.log = logger

    def step(self):
        ctx = self.a['eagle'].observe()
        candidates = self.a['trinity'].propose(ctx, policies=["SAFE","BALANCED","AGGRESSIVE"], k=3)
        safe = [c for c in candidates if self.a['safety'].pass_check(c)]
        results = []
        for c in safe:
            m = self.a['sandbox'].run(c)
            if violates(m, self.cons):
                self.a['safety'].kill_switch("constraint_violation", m)
                continue
            J = score(m, self.w)
            results.append((c, m, J))
            self.a['audit'].log(ctx, c, m, J)
        best = max(results, key=lambda x: x[2]) if results else None
        if best:
            self.a['hims'].update(ctx, best)
        self.w = self.a['optim'].adapt(self.w, self.a['audit'].tail(100))
        return best
