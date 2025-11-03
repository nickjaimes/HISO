import argparse, yaml, time
from ..core.controller import HISOController
from ..core.safety import Safety
from ..core.sandbox import Sandbox
from ..optimizers.bandit import BanditOptim
from ..adapters.trinity import TrinityAdapter
from ..adapters.eagle import EagleAdapter
from ..adapters.sg_hims import HIMSAdapter

class Audit:
    def __init__(self): self.rows=[]
    def log(self, ctx, c, m, J): self.rows.append({'ctx':ctx,'c':c,'m':m,'J':J})
    def tail(self, n=100): return self.rows[-n:]

def load_yaml(path):
    with open(path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

def run(k, iterations, profile):
    cons = load_yaml('hiso/data/constraints.yaml')['limits']
    w = load_yaml('hiso/data/weights.yaml')
    safety = Safety()
    sandbox = Sandbox(profile=profile)
    adapters = {
        'trinity': TrinityAdapter(),
        'eagle': EagleAdapter(),
        'hims': HIMSAdapter(),
        'audit': Audit(),
        'safety': safety,
        'sandbox': sandbox,
        'optim': BanditOptim(),
    }
    hiso = HISOController(adapters, cons, w)
    for i in range(iterations):
        best = hiso.step()
        if best:
            c,m,J = best
            print(f"[ITER {i+1}] policy={c['policy']} S={m['S']:.3f} L={m['L']:.1f}ms E={m['E']:.1f} M={m['M']:.1f} K={m['K']:.3f} C={m['C']:.3f} => J={J:.3f}")
        time.sleep(0.01)

def main():
    parser = argparse.ArgumentParser(prog='hiso')
    sub = parser.add_subparsers(dest='cmd')
    r = sub.add_parser('run')
    r.add_argument('--k', type=int, default=3)
    r.add_argument('--iterations', type=int, default=10)
    r.add_argument('--profile', type=str, default='edge_mac2015')
    args = parser.parse_args()
    if args.cmd == 'run':
        run(args.k, args.iterations, args.profile)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
