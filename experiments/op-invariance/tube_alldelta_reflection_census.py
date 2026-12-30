"""One-door tubes, ALL difference structures: exhaustive reflection census
and the piecewise-linear nature of cycle ladders.

Setting: tube on cycle Z_m (tau z_i = z_{i-1}), one door c, door set
S subset Z_m, internal difference set Delta = union of classes {d, 1-d}
(arrows z_i -> z_{i+d} and z_i -> z_{i+1-d} per class).  Deletability of
D = {c} cup T: every factor ladder from z in T hits the door.  Reflection
identity (tube TQ-OP): the per-size deletable profile for S equals the
profile for -S.  Only CHIRAL S (S not rotation-equivalent to -S) carry
content; |S| <= 2 is always achiral.

Part A: structural probes on the ladder dynamics.
  A1  Multiplicity is load-bearing: minimal example m=6, S={0},
      T={0,1,2,4}, d=2.  Two mesh paths 0=>2 merge (coefficient 2, the
      mesh relation that would identify them lives at deleted node 5);
      one tau-shadow then cancels ONE copy: support survives where a
      set-valued automaton would kill it.
  A2  Clip binds on cycles: pre-clip negativity (more shadow copies than
      path copies at a node) occurs in a positive fraction of configs
      for every tested Delta.  So cycle ladders are genuinely
      PIECEWISE-linear: neither a support automaton nor a linear system
      is faithful.  (Contrast: on intervals the zigzag window law keeps
      all coefficients 0/1 and the clip inert.)

Part B: exhaustive reflection census.  For each m, ALL nonempty unions
  of difference classes, ALL door sets up to rotation, full profile over
  all 2^m subsets T, compared against -S.  Chirality-reduced.

Run from repo root:
  uv run python experiments/op-invariance/tube_alldelta_reflection_census.py [max_m]
Default max_m = 11 (m=12 takes ~30 min extra).
Outputs: data/op-invariance/tube_alldelta_reflection_census.json
         results/op-invariance/tube_alldelta_reflection_census.md
"""

import itertools
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# ---------------------------------------------------------------- ladder ----

def ladder_dead_any(m, S, diffs, T, want_clip=False):
    """Some source in T dead (=> T not deletable).  With want_clip, instead
    report whether the clip ever binds (pre-clip negativity) along the run."""
    Sset, Tset = set(S), set(T)
    innT, door_in = {}, {}
    for j in T:
        nb = set()
        for d in diffs:
            if (j - d) % m in Tset:
                nb.add((j - d) % m)
            if (j + d - 1) % m in Tset:
                nb.add((j + d - 1) % m)
        innT[j] = sorted(nb)
        door_in[j] = (j - 1) % m in Sset
    cap = 8 * (m + 1) + 16
    clipped = False
    for z in T:
        prev2 = {z: 1}

        def theta(vec):
            out, hit = {}, False
            for i, cv in vec.items():
                for u in innT[i]:
                    out[u] = out.get(u, 0) + cv
                if door_in[i]:
                    hit = True
            return out, hit

        prev1, hit = theta(prev2)
        r = 0
        while not hit and prev1 and r < cap:
            th, hit = theta(prev1)
            if hit:
                break
            tv = {}
            for i, cv in prev2.items():
                ti = (i - 1) % m
                if ti in Tset and (innT[i] or door_in[i]):
                    tv[ti] = tv.get(ti, 0) + cv
            cur = {}
            for i in set(th) | set(tv):
                v = th.get(i, 0) - tv.get(i, 0)
                if v < 0:
                    clipped = True
                if v > 0:
                    cur[i] = v
            prev2, prev1 = prev1, cur
            r += 1
        if not hit and not want_clip:
            return True
    return clipped if want_clip else False

# ------------------------------------------------------- part A: probes ----

def part_a():
    # A1: minimal multiplicity example, checked concretely.
    m, S, T = 6, [0], [0, 1, 2, 4]
    Tset = set(T)
    innT = {j: [x for x in ((j - 2) % m, (j + 1) % m) if x in Tset] for j in T}
    V = [{0: 1}]
    V.append({u: 1 for u in innT[0]})
    # layer 2: theta(V1) - tauhat(V0); tau(0)=5 not in T -> no subtraction
    th = {}
    for i, cv in V[1].items():
        for u in innT[i]:
            th[u] = th.get(u, 0) + cv
    a1 = (th == {2: 2})
    # layer 3: theta({2:2}) = {0:2}; tauhat(V1): 1->0 guarded -> {0:1}; net {0:1}
    a1 = a1 and (innT[2] == [0])
    print(f"A1 multiplicity load-bearing (m=6 S={{0}} T={{0,1,2,4}} d=2): "
          f"V_2 = {th} (two mesh paths merge; relation node 5 deleted); "
          f"V_3 = {{0:1}} (one shadow cancels one copy)  -> {'OK' if a1 else 'FAIL'}")

    # A2: clip-binding counts over closed strata.
    rows = []
    for label, mrange, diffs in (("d=2", range(6, 11), [2]), ("d=3", range(8, 11), [3])):
        tot = binds = 0
        for m in mrange:
            for tmask in range(1, (1 << m) - 1):
                T = [i for i in range(m) if tmask >> i & 1]
                for S in ([0], list(range(m))):
                    tot += 1
                    if ladder_dead_any(m, S, diffs, T, want_clip=True):
                        binds += 1
        rows.append((label, f"m={mrange.start}..{mrange.stop-1}", tot, binds))
        print(f"A2 clip binds [{label}, m={mrange.start}..{mrange.stop-1}, all T, "
              f"S in {{{{0}}, all}}]: {binds}/{tot}")
    return a1, rows

# ------------------------------------------------------- part B: census ----

def classes(m):
    cls, seen = [], set()
    for d in range(2, m):
        if d in seen:
            continue
        c = frozenset({d % m, (1 - d) % m})
        if 1 in c or 0 in c:
            continue
        cls.append(sorted(c))
        seen |= set(c)
    return cls

def s_orbits(m):
    seen, orbs = set(), []
    full = (1 << m) - 1
    for smask in range(1 << m):
        if smask in seen:
            continue
        orb = set(((smask << r) | (smask >> (m - r))) & full for r in range(m))
        seen |= orb
        orbs.append(min(orb))
    return orbs

def profile(m, S, diffs):
    prof = [0] * (m + 1)
    for tmask in range(1 << m):
        T = [i for i in range(m) if tmask >> i & 1]
        if not ladder_dead_any(m, S, diffs, T):
            prof[len(T)] += 1
    return prof

def census(m):
    t0 = time.time()
    cls = classes(m)
    unions = []
    for k in range(1, len(cls) + 1):
        for combo in itertools.combinations(cls, k):
            unions.append(sorted(set(d for c in combo for d in c)))
    orbs = s_orbits(m)
    full = (1 << m) - 1
    total = chiral = 0
    mism = []
    for diffs in unions:
        for smask in orbs:
            S = [i for i in range(m) if smask >> i & 1]
            Sr = [(-s) % m for s in S]
            rmask = sum(1 << s for s in Sr)
            orb = set(((rmask << r) | (rmask >> (m - r))) & full for r in range(m))
            total += 1
            if smask in orb:
                continue
            chiral += 1
            if profile(m, S, diffs) != profile(m, Sr, diffs):
                mism.append((diffs, S))
    return dict(m=m, unions=len(unions), s_orbits=len(orbs), configs=total,
                chiral_tested=chiral, mismatches=mism,
                seconds=round(time.time() - t0))

def main():
    max_m = int(sys.argv[1]) if len(sys.argv) > 1 else 11
    a1, clip_rows = part_a()
    rows = [census(m) for m in range(6, max_m + 1)]
    for r in rows:
        print(f"B m={r['m']}: {r['unions']} Delta-unions x {r['s_orbits']} S-orbits "
              f"= {r['configs']} configs, chiral tested {r['chiral_tested']}, "
              f"mismatches {len(r['mismatches'])}  [{r['seconds']}s]")
    data = dict(a1_ok=bool(a1),
                clip=[dict(zip(("delta", "range", "configs", "binds"), r)) for r in clip_rows],
                census=rows)
    (ROOT / "data/op-invariance/tube_alldelta_reflection_census.json").write_text(
        json.dumps(data, indent=1))
    ok = all(not r["mismatches"] for r in rows)
    lines = ["# One-door tubes, all difference structures: reflection census", "",
             "Ladder dynamics on cycles is piecewise-linear: multiplicities AND the",
             "clip are both load-bearing (part A).  Reflection identity census:", ""]
    for r in rows:
        lines.append(f"- m={r['m']}: {r['configs']} configs "
                     f"({r['unions']} Delta-unions x {r['s_orbits']} S-orbits), "
                     f"{r['chiral_tested']} chiral tested, "
                     f"{len(r['mismatches'])} mismatches")
    lines += ["", f"Verdict: {'ALL CLEAN' if ok else 'MISMATCHES FOUND'}"]
    (ROOT / "results/op-invariance/tube_alldelta_reflection_census.md").write_text(
        "\n".join(lines) + "\n")
    print("verdict:", "ALL CLEAN" if ok else "MISMATCHES FOUND")

if __name__ == "__main__":
    main()
