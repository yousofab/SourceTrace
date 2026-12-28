"""Export a labelled synthetic session to stdout. Never supply participant records."""
from argparse import ArgumentParser
from model import *

def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument('--list',type=int,default=0,choices=range(256),metavar='0..255')
    p.add_argument('--seed',type=int,default=888)
    p.add_argument('--stress',action='store_true')
    p.add_argument('--effect',type=float,choices=[0,-.06,-.12,-.18],default=-.12)
    p.add_argument('--language',choices=['fa','en'],default='fa')
    a=p.parse_args()
    z=simulate(np.array([a.list]),np.random.default_rng(a.seed),effect=a.effect,stress=a.stress)
    result=bridge(z,language=a.language)[0]
    print(json.dumps(dict(synthetic=True,settings=vars(a),truth=dict(zip(TRAITS,z['traits'][0].tolist())),
                          session=result),ensure_ascii=False,indent=2))
if __name__=='__main__':main()
