#!/usr/bin/env python3
"""Run the QPA periodic-Serre-formal check on every HIT line of a scan file."""
import sys, ast, json, time
from periodic_sf import check
from lattice_sf import comb_serre_formal
primes = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [2]
hits = []
for line in open(sys.argv[1]):
    if line.startswith('HIT'):
        parts = line.split(' ', 2)
        n = int(parts[1]); rest = parts[2]
        up = ast.literal_eval(rest[:rest.index(')') + 1])
        hits.append(up)
print(f"# {len(hits)} hits in {sys.argv[1]}, primes {primes}", flush=True)
bad = 0
t0 = time.time()
for k, up in enumerate(hits):
    ok, ns, pi = comb_serre_formal(up)
    for p in primes:
        r = check(up, p)
        qn = [len(o['steps']) for o in r['orbits']]
        qpi = [o['P'] for o in r['orbits']]
        tag = ("OK slope=%s" % r.get('slopes')) if r['periodic'] and qn == ns and qpi == pi else "MISMATCH"
        if not tag.startswith("OK"):
            bad += 1
            print(f"{tag} n={len(up)} p={p} up={up} comb_ns={ns} comb_pi={pi} qpa_ns={qn} qpa_pi={qpi} periodic={r['periodic']} {r.get('reason','')}", flush=True)
            for o in r['orbits']:
                if o['status'] != 'projective':
                    print("   orbit", o['I'], o['status'], o['steps'], flush=True)
    if (k + 1) % 50 == 0:
        print(f"# {k+1}/{len(hits)} done, {bad} problems, {time.time()-t0:.0f}s", flush=True)
print(f"# finished: {len(hits)} hits, {bad} problems, {time.time()-t0:.0f}s")
