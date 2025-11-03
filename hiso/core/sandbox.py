import random, time

class Sandbox:
    def __init__(self, profile='edge_mac2015'):
        self.profile = profile
    def run(self, candidate):
        # Simulate latency & metrics
        time.sleep(0.01)
        # Candidate encodes policy 'SAFE'|'BALANCED'|'AGGRESSIVE'
        base = {'SAFE':(0.75, 120, 12, 2, 0.05, 0.01),
                'BALANCED':(0.80, 160, 14, 3, 0.08, 0.02),
                'AGGRESSIVE':(0.86, 220, 18, 4, 0.14, 0.03)}
        S,L,E,M,K,C = base.get(candidate.get('policy','SAFE'), base['SAFE'])
        # Add small randomness
        jitter = lambda v, pct=0.05: v*(1+(random.random()-0.5)*2*pct)
        S,L,E,M,K,C = map(jitter, (S,L,E,M,K,C))
        return {'S':S, 'L':L, 'E':E, 'M':M, 'K':K, 'C':C}
