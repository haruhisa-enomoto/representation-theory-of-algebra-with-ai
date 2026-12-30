"""Sharpen the ternary-normal coordinate bound using rank-three corners.

Every rank-three convex g-polytope in the source table lies in [-2,2]^3.
For x in a convex rank-four g-polytope, the segment from x to the opposite
signed e_j meets x_j=0 at x_i/(1+|x_j|). Hence |x_i|<=2(1+|x_j|).
Apply this necessary condition to the complete vertex superset.
"""

import argparse
from datetime import datetime
from itertools import product
import json
from math import gcd
from pathlib import Path
import platform
import sys


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vertices",type=Path,default=Path("data/g-fan-classification/rank-four-ray-bound.json"))
    parser.add_argument("--rank-three",type=Path,default=Path("data/g-fan-classification/rank-four-products.json"))
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    source=json.loads(args.rank_three.read_text())["rank_three_fans"]
    assert {r["source_table_number"] for r in source} == set(range(1,62))
    corner_bound=max(abs(x) for r in source for v in r["rays"] for x in v)
    assert corner_bound == 2
    vertices=json.loads(args.vertices.read_text())["vertices"]
    def possible(v):
        return all(abs(x)<=2*(1+abs(y)) for x in v for y in v)
    vertices=[v for v in vertices if possible(v)]
    bound=max(abs(x) for v in vertices for x in v)
    # This is a finite necessary ray universe, not a list of realizable rays.
    rays=[v for v in product(range(-bound,bound+1),repeat=4)
          if gcd(*v)==1 and abs(sum(v))<=1 and possible(v)
          and (all(v) or max(map(abs,v))<=2)]
    result={"date":datetime.now().astimezone().isoformat(),"python":platform.python_version(),
            "command":[sys.executable,*sys.argv], "rank_three_coordinate_bound":corner_bound,
            "scope":"Necessary vertex candidates filtered by all rank-three corner coordinate bounds; then primitive lattice points satisfying the resulting necessary ray conditions",
            "candidate_vertices":len(vertices),"coordinate_bound":bound,
            "necessary_ray_universe_size":len(rays),"vertices":vertices,"necessary_rays":rays}
    args.out.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k not in ("vertices","necessary_rays")},indent=2))


if __name__=="__main__":
    main()
