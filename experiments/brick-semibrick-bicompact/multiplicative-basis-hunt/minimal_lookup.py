"""Same selection as minimal.py for one dimension, with the verdicts of the quotients looked up.
python minimal_lookup.py LOWERFILE UPPERFILE NPROC
UPPERFILE: scan_mono.py output for dimension d; LOWERFILE: for dimension d - 1 (all quivers).
A quotient by a maximal path of length at least two lives on the same quiver and has dimension d - 1,
so its verdict is read from LOWERFILE through the canonical form of enum_mono.  A quotient by an arrow
that lies on no longer nonzero path changes the quiver and is decided directly, as in minimal.py."""
import sys, json, os
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
from multiprocessing import Pool
import enum_mono, engine

LOWER = {}
QUIVERS = enum_mono.quivers()
SYMS = {}


def syms_of(qi):
    if qi not in SYMS:
        SYMS[qi] = enum_mono.symmetries(QUIVERS[qi])
    return SYMS[qi]


def work(r):
    arrows = [tuple(a) for a in r['arrows']]
    paths = [tuple(p) for p in r['paths']]
    assert arrows == enum_mono.arrows_of(QUIVERS[r['q']])
    na = len(arrows)
    pset = set(paths) | {(a,) for a in range(na)}
    for p in paths + [(a,) for a in range(na)]:          # looked-up quotients first
        if any((p + (a,)) in pset or ((a,) + p) in pset for a in range(na)):
            continue
        if len(p) > 1:
            key = enum_mono.canon([x for x in paths if x != p], syms_of(r['q']))
            st = LOWER[r['q'], key]
        else:
            keep = [a for a in range(na) if a != p[0]]
            ren = {a: n for n, a in enumerate(keep)}
            st = engine.classify(engine.monomial_algebra([arrows[a] for a in keep],
                                                         [tuple(ren[a] for a in x) for x in paths]))['status']
        if st != 'finite':
            return None
    return r


if __name__ == '__main__':
    NP = int(sys.argv[3])
    for l in open(sys.argv[1]):
        r = json.loads(l)
        if 'status' in r:
            LOWER[r['q'], tuple(tuple(p) for p in r['paths'])] = r['status']
    rows = []
    for l in open(sys.argv[2]):
        r = json.loads(l)
        if r.get('status') in ('E-infinite', 'CANDIDATE'):
            rows.append(r)
    with Pool(NP) as pool:
        for r in pool.imap_unordered(work, rows, chunksize=256):
            if r is not None:
                print(json.dumps({k: r[k] for k in ('dim', 'arrows', 'paths', 'cartan', 'status', 'witness', 'coranks', 'tits', 'chambers') if k in r}), flush=True)
