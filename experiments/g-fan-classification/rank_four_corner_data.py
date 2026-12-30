"""Exhaust rank-four l/r data whose four rank-three restrictions occur.

The h entries are intentionally discarded: passage to an idempotent corner
can create arrows. The l/r entries restrict without change. This is only
a necessary compatibility census, with no claim of rank-four realization.
"""

import argparse
from collections import Counter, defaultdict
from datetime import datetime
from itertools import permutations
import json
from pathlib import Path
import platform
import sys


def images(data, n):
    pairs = [(i,j) for i in range(n) for j in range(n) if i != j]
    lookup = dict(zip(pairs, data))
    for p in permutations(range(n)):
        yield tuple(lookup[p[i],p[j]] for i,j in pairs)
        yield tuple(lookup[p[j],p[i]][::-1] for i,j in pairs)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rank-three", type=Path, default=Path("data/g-fan-classification/rank-three-data.json"))
    parser.add_argument("--out", type=Path, required=True)
    args=parser.parse_args()
    source=json.loads(args.rank_three.read_text())
    triples=set()
    for row in source["candidates"]:
        if not row["excluded_by_gen_x"]:
            triples.update(images(tuple(d[:2] for d in row["data"]),3))
    by01=defaultdict(list)
    by01and02=defaultdict(list)
    for t in sorted(triples):
        by01[t[0],t[2]].append(t)
        by01and02[t[0],t[2],t[1],t[4]].append(t)
    rows=set()
    for a in sorted(triples):  # vertices 0,1,2
        for b in by01[a[0],a[2]]:  # vertices 0,1,3
            for c in by01and02[a[1],a[4],b[1],b[4]]:  # vertices 0,2,3
                last=(a[3],b[3],a[5],c[3],b[5],c[5])  # vertices 1,2,3
                if last in triples:
                    rows.add((a[0],a[1],b[1],a[2],a[3],b[3],a[4],a[5],c[3],b[4],b[5],c[5]))
    remaining=set(rows)
    representatives=[]
    while remaining:
        row=min(remaining)
        orbit=set(images(row,4))
        assert orbit <= rows
        remaining.difference_update(orbit)
        representatives.append({"lr_data":row,"orbit_size":len(orbit)})
    result={
        "date":datetime.now().astimezone().isoformat(), "command":[sys.executable,*sys.argv],
        "python":platform.python_version(),
        "scope":"All ordered rank-four l/r data with each three-vertex restriction in the published rank-three realizable list; necessary data only",
        "pairs_zero_based":[(i,j) for i in range(4) for j in range(4) if i!=j],
        "raw_rank_four_data":4**12, "ordered_rank_three_lr_patterns":len(triples),
        "compatible_labelled_rank_four_data":len(rows), "compatible_orbits":len(representatives),
        "orbit_size_histogram":dict(sorted(Counter(r['orbit_size'] for r in representatives).items())),
        "representatives":representatives,
    }
    args.out.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k!='representatives'},indent=2))


if __name__=="__main__":
    main()
