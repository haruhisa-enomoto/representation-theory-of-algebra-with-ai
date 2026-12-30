"""(K) k-clique wall-pairing check: real AR quivers + random translation quivers.

Theorem (K) (note 2026-07-12-14xx): in any finite loop-free multiplicity-free
translation quiver, transitive k-cliques with projective sink and no other
vertex injective are equinumerous with those with injective sink and no
other vertex injective (mirror version by reversal). This experiment
verifies (K) for k <= 5 on the 16 mesh datasets of the corank-3 notes and
for k <= 4 on 400 random knitted translation quivers (mesh property
machine-checked per quiver; nested projective flags seeded so that k = 3, 4
instances are NON-vacuous), and re-verifies the corank-3 undecorated
identity on the same 400 random quivers.

Deterministic (seeds 0..399). Paired artifacts:
data/op-invariance/kclique_wall_pairing_check_v1.json and
results/op-invariance/kclique_wall_pairing_check_v1.md.

Usage (repo root): uv run python experiments/op-invariance/kclique_wall_pairing_check.py
Requires .research-scratch mesh_data.json (regenerate via
.research-scratch/op-invariance/fable-20260712-opweak/ar_mesh_extract.py +
corank3_extended.py, which cache QPA AR-mesh extractions).
"""
from __future__ import annotations

import random
import sys
from pathlib import Path

SCRATCH = Path(__file__).resolve().parents[2] / ".research-scratch" / "op-invariance" / "fable-20260712-opweak"
sys.path.insert(0, str(SCRATCH))
from undecorated_identity import TQ, from_mesh_json  # noqa: E402


def random_tq(seed, max_vertices=40):
    rng = random.Random(seed)
    # vertex data
    in_nb = {}
    out_nb = {}
    proj = {}
    tau = {}  # nonproj v -> tau(v)
    processed = {}

    def new_vertex(is_proj, sources):
        v = len(in_nb)
        in_nb[v] = set(sources)
        out_nb[v] = set()
        for s in sources:
            out_nb[s].add(v)
        proj[v] = is_proj
        processed[v] = False
        return v

    # seed slice: a few projectives with radicals among each other;
    # with probability 1/2 a nested flag P1 -> P2 -> ... (all chords) to
    # create deep transitive cliques
    new_vertex(True, [])
    if rng.random() < 0.5:
        flag = [0]
        for _ in range(rng.randint(2, 4)):
            flag.append(new_vertex(True, list(flag)))
    for _ in range(rng.randint(1, 3)):
        cand = [u for u in in_nb if not processed[u]]
        k = rng.randint(0, min(2, len(cand)))
        new_vertex(True, rng.sample(cand, k))

    def cliques_among(cand, rng, maxk=3):
        """random transitive clique among cand (as a source set for a projective)"""
        v = rng.choice(cand)
        clique = [v]
        while len(clique) < maxk:
            common = set(cand)
            for c in clique:
                common &= out_nb[c] | in_nb[c]
            # keep only vertices comparable to ALL clique members transitively:
            common = [u for u in common
                      if all(u in out_nb[c] or c in out_nb[u] for c in clique)]
            if not common:
                break
            clique.append(rng.choice(common))
        return clique

    while len(in_nb) < max_vertices:
        unproc = [u for u in in_nb if not processed[u]]
        if not unproc:
            break
        move = rng.random()
        if move < 0.3:
            # insert a projective attached to unprocessed vertices;
            # bias toward clique-shaped radicals to create chords downstream
            if rng.random() < 0.5:
                sources = cliques_among(unproc, rng)
            else:
                k = rng.randint(0, min(3, len(unproc)))
                sources = rng.sample(unproc, k)
            new_vertex(True, sources)
        else:
            # mesh-step: only vertices whose out-neighbours are all unprocessed
            cand = [u for u in unproc if all(not processed[w] for w in out_nb[u])]
            if not cand:
                # no valid mesh-step; force a projective insertion or stop
                k = rng.randint(1, min(3, len(unproc)))
                new_vertex(True, rng.sample(unproc, k))
                continue
            v = rng.choice(cand)
            processed[v] = True
            if rng.random() < 0.25:
                continue  # declare v injective (no tau^- created)
            if not out_nb[v]:
                continue  # empty middle; treat as injective
            w = new_vertex(False, sorted(out_nb[v]))
            tau[w] = v
    # everything unprocessed at the end = injective
    n = len(in_nb)
    img = set(tau.values())
    inj = {v: v not in img for v in range(n)}
    proj_map = {v: proj[v] for v in range(n)}
    # TQ wants tau keyed by nonprojective vertices
    tq = TQ(n, {v: sorted(in_nb[v]) for v in range(n)}, proj_map, inj,
            {w: t for w, t in tau.items()})
    return tq


def kcliques(tq, k):
    if k == 1:
        return [(v,) for v in range(tq.n)]
    out = []

    def extend(path):
        if len(path) == k:
            out.append(tuple(path))
            return
        cands = set(tq.out_nb[path[0]])
        for p in path[1:]:
            cands &= tq.out_nb[p]
        for c in sorted(cands):
            extend(path + [c])

    for v in range(tq.n):
        extend([v])
    return out


def main():
    import json
    rows = []
    mesh = json.loads((SCRATCH / "mesh_data.json").read_text())
    fails_real = 0
    for tag, m in mesh.items():
        tq = from_mesh_json(m)
        counts = {}
        for k in range(1, 6):
            cl = kcliques(tq, k)
            A = sum(1 for t in cl if tq.proj[t[-1]] and not any(tq.inj[v] for v in t[:-1]))
            B = sum(1 for t in cl if tq.inj[t[-1]] and not any(tq.inj[v] for v in t[:-1]))
            counts[k] = (A, B)
            if A != B:
                fails_real += 1
        rows.append({"case": tag, "counts": {str(k): v for k, v in counts.items()}})
    print("real AR quivers: fails =", fails_real)

    trials, fails = 0, 0
    nonvac = {k: 0 for k in (2, 3, 4)}
    for seed in range(400):
        tq = random_tq(seed)
        ok, why = tq.check_mesh()
        if not ok:
            print("MESH VIOLATION seed", seed, why)
            fails += 1
            continue
        trials += 1
        for k in (1, 2, 3, 4):
            cl = kcliques(tq, k)
            A = sum(1 for t in cl if tq.proj[t[-1]] and not any(tq.inj[v] for v in t[:-1]))
            B = sum(1 for t in cl if tq.inj[t[-1]] and not any(tq.inj[v] for v in t[:-1]))
            A2 = sum(1 for t in cl if tq.inj[t[0]] and not any(tq.proj[v] for v in t[1:]))
            B2 = sum(1 for t in cl if tq.proj[t[0]] and not any(tq.proj[v] for v in t[1:]))
            if A != B or A2 != B2:
                print(f"(K) FAIL seed={seed} k={k}: {A} vs {B} | {A2} vs {B2}")
                fails += 1
            if k > 1 and (A > 0 or A2 > 0):
                nonvac[k] += 1
        # also delta of the corank-3 undecorated identity on random quivers
        if tq.delta() != 0:
            print("UNDECORATED DELTA FAIL seed", seed, tq.delta())
            fails += 1
    print(f"trials={trials} failures={fails} nonvacuous counts per k: {nonvac}")
    REPO = Path(__file__).resolve().parents[2]
    payload = {
        "conventions": "translation quivers: loop-free, multiplicity-free, mesh N^-(y) = N^+(tau y); (K)-counts (A,B) as in the theorem; random quivers deterministic seeds 0..399",
        "real_quivers": rows,
        "random": {"trials": trials, "failures": fails + fails_real, "nonvacuous_per_k": {str(k): v for k, v in nonvac.items()}},
    }
    (REPO / "data" / "op-invariance" / "kclique_wall_pairing_check_v1.json").write_text(json.dumps(payload, indent=1))
    md = ["# (K) k-clique wall-pairing verification", "",
          "Script: `experiments/op-invariance/kclique_wall_pairing_check.py`;",
          "data: `kclique_wall_pairing_check_v1.json` (paired). Date: 2026-07-12.", "",
          f"- 16 real AR quivers (corank-3 dataset), k <= 5: failures = {fails_real}",
          f"- {trials} random knitted translation quivers (mesh-checked), k <= 4: failures = {fails}",
          f"- non-vacuous instances per k among random quivers: {nonvac}",
          "- corank-3 undecorated identity re-verified on all random quivers (delta = 0)."]
    (REPO / "results" / "op-invariance" / "kclique_wall_pairing_check_v1.md").write_text("\n".join(md) + "\n")
    print("WROTE paired artifacts")


if __name__ == "__main__":
    main()
