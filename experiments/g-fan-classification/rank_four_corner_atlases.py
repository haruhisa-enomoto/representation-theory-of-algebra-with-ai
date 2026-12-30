"""Enumerate all compatible rank-three corner fans and test facet lifts.

The full finite scope is the 486 labelled fans obtained from Paper III's
61 representatives, assigned to four coordinate hyperplanes with matching
coordinate-plane restrictions. Global equivalence is S4 times one sign.
"""

import argparse
from collections import Counter, defaultdict
from datetime import datetime
from itertools import permutations
import json
from pathlib import Path
import platform
import sys
import time

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))

import numpy
import sympy
from lib.g_fan_completion import corner_normal_obstruction, corner_ray_candidates
from lib.g_fan_geometry import block_sizes, coordinate_subfan, transform


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rank-three",type=Path,default=Path("data/g-fan-classification/rank-four-products.json"))
    parser.add_argument("--universe",type=Path,default=Path("data/g-fan-classification/rank-four-corner-bound.json"))
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    start=time.monotonic()
    sources=json.loads(args.rank_three.read_text())["rank_three_fans"]
    universe=json.loads(args.universe.read_text())["necessary_rays"]
    group3=[(p,s) for p in permutations(range(3)) for s in (-1,1)]
    provenance={}
    for row in sources:
        f=tuple(map(tuple,row["rays"])),tuple(map(tuple,row["maximal_cones"]))
        for p,s in group3:
            provenance.setdefault(transform(f,p,s),{"source_table_number":row["source_table_number"],"permutation":p,"sign":s})
    fans=sorted(provenance)
    index={f:i for i,f in enumerate(fans)}
    action3={(p,s):[index[transform(f,p,s)] for f in fans] for p,s in group3}
    profiles=[tuple(coordinate_subfan(f,p) for p in ((0,1),(0,2),(1,2))) for f in fans]
    by01,by01and02,byall=defaultdict(list),defaultdict(list),defaultdict(list)
    for i,(a,b,c) in enumerate(profiles):
        by01[a].append(i)
        by01and02[a,b].append(i)
        byall[a,b,c].append(i)
    atlases=set()
    for a,(a01,a02,a12) in enumerate(profiles):
        for b in by01[a01]:
            _,b03,b13=profiles[b]
            for c in by01and02[a02,b03]:
                _,_,c23=profiles[c]
                for d in byall[a12,b13,c23]:
                    atlases.add((d,c,b,a))
    actions=[]
    for p in permutations(range(4)):
        for s in (-1,1):
            maps=[]
            for j in range(4):
                old=[k for k in range(4) if k!=p[j]]
                q=tuple(old.index(p[k]) for k in range(4) if k!=j)
                maps.append((p[j],action3[q,s]))
            actions.append(maps)
    remaining=set(atlases)
    orbits=[]
    for a in sorted(atlases):
        if a not in remaining:
            continue
        orbit={tuple(m[a[j]] for j,m in maps) for maps in actions}
        if not orbit<=atlases:
            raise AssertionError("Atlas set is not closed under projective-coordinate symmetries")
        remaining.difference_update(orbit)
        corners=tuple(fans[i] for i in a)
        obstruction=corner_normal_obstruction(corners)
        row={"index":len(orbits),"corners":a,"orbit_size":len(orbit),"normal_obstruction":obstruction}
        if obstruction is None:
            rays=corner_ray_candidates(corners,universe)
            boundary=tuple(v for v in rays if not all(v))
            row.update(block_sizes=block_sizes((boundary,())),
                       candidate_rays=len(rays),full_support_candidates=sum(all(v) for v in rays))
        orbits.append(row)
    if remaining or sum(row["orbit_size"] for row in orbits)!=len(atlases):
        raise AssertionError("Orbit decomposition failed")
    passing=[r for r in orbits if r["normal_obstruction"] is None]
    result={
        "date":datetime.now().astimezone().isoformat(),"command":[sys.executable,*sys.argv],
        "python":platform.python_version(),"numpy":numpy.__version__,"sympy":sympy.__version__,
        "scope":"All compatible collections of four published convex rank-three g-fans, modulo S4 and simultaneous sign reversal; necessary facet-normal extension test only",
        "source":"arXiv:2508.18678v1", "input_rank_three":str(args.rank_three),"input_ray_universe":str(args.universe),
        "indexing":"All indices zero-based. corners[j] omits coordinate j; remaining coordinates are increasing.",
        "labelled_rank_three_fans":len(fans),"labelled_atlases":len(atlases),"atlas_orbits":len(orbits),
        "orbit_size_histogram":dict(sorted(Counter(r["orbit_size"] for r in orbits).items())),
        "excluded_by_normal_lift":len(orbits)-len(passing),"passing_normal_lift":len(passing),
        "passing_block_counts":{str(k):v for k,v in sorted(Counter(tuple(r["block_sizes"]) for r in passing).items())},
        "elapsed_seconds":time.monotonic()-start,
        "fans":[{"index":i,"rays":f[0],"maximal_cones":f[1],**provenance[f]} for i,f in enumerate(fans)],
        "orbits":orbits,
    }
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k not in ("fans","orbits")},indent=2))


if __name__=="__main__":
    main()
