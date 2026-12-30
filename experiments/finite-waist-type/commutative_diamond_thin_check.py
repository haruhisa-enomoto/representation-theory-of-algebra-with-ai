"""One fixed comparison: thin modules of the commutative diamond over GF(3)."""
from __future__ import annotations
from collections import defaultdict
from datetime import datetime
from importlib.metadata import version
from itertools import product
import json
from pathlib import Path
import qpa

VERTICES = ["1", "2", "3", "4"]
ARROWS = [("1", "2", "a"), ("1", "3", "b"),
          ("2", "4", "c"), ("3", "4", "d")]

def waist_profile(module):
    sub = module.all_submodules().flattened
    waists = [
        inc.source.dimension_vector
        for inc in sub
        if 0 < inc.source.dimension < module.dimension
        and all(inc.lift_inclusion(other) is not None
                or other.lift_inclusion(inc) is not None for other in sub)
    ]
    return {"submodules": len(sub), "waists": waists}

def main():
    field = qpa.Field.prime(3)
    path = qpa.PathAlgebra(field, qpa.Quiver(VERTICES, ARROWS))
    gens = {name: path.generator(name) for _, _, name in ARROWS}
    comm = path.quotient([gens["a"] * gens["c"] - gens["b"] * gens["d"]])
    free = path.quotient([])
    rows = []
    representatives = defaultdict(list)
    attempted = rejected = 0
    for dims in product((0, 1), repeat=4):
        if not any(dims):
            continue
        active = [(s, t, name) for s, t, name in ARROWS
                  if dims[int(s)-1] and dims[int(t)-1]]
        for values in product(range(3), repeat=len(active)):
            attempted += 1
            matrices = [(arrow[2], [[value]]) for arrow, value in zip(active, values)]
            try:
                module = comm.module_from_integer_matrices(list(dims), matrices)
            except qpa.RelationNotSatisfiedError:
                rejected += 1
                continue
            profile = waist_profile(module)
            row = {"dimension_vector": list(dims),
                   "arrows": dict(zip((a[2] for a in active), values)), **profile}
            if profile["waists"]:
                candidates = representatives[dims]
                match = next((i for i, previous in enumerate(candidates)
                              if module.isomorphic_to(previous)), None)
                if match is None:
                    match = len(candidates)
                    candidates.append(module)
                row["waist_isomorphism_class"] = list(dims) + [match]
            rows.append(row)
    controls = []
    free_modules = []
    for lam in (1, 2):
        matrices = [(name, [[lam if name == "d" else 1]]) for _, _, name in ARROWS]
        module = free.module_from_integer_matrices([1]*4, matrices)
        free_modules.append(module)
        controls.append({"algebra": "path diamond", "lambda": lam, **waist_profile(module)})
        valid = True
        try:
            comm.module_from_integer_matrices([1]*4, matrices)
        except qpa.RelationNotSatisfiedError:
            valid = False
        assert valid == (lam == 1)
        controls[-1]["satisfies_commutativity"] = valid
    assert not free_modules[0].isomorphic_to(free_modules[1])
    counts = [{"dimension_vector": list(dims), "classes": len(reps)}
              for dims, reps in sorted(representatives.items())]
    data = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "qpa_version": version("qpa-rust"), "field": "GF(3)",
        "conventions": "right modules, row action, traversal-order products",
        "quiver": ARROWS, "relation": "ac-bd",
        "algebra_dimension": comm.dimension(),
        "attempted_thin_presentations": attempted,
        "relation_rejections": rejected,
        "valid_thin_presentations": len(rows),
        "waist_presentations": sum(bool(r["waists"]) for r in rows),
        "waist_classes": sum(len(reps) for reps in representatives.values()),
        "waist_class_counts": counts,
        "controls": controls, "rows": rows
    }
    target = Path("data/finite-waist-type/commutative_diamond_thin_check.json")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(data, indent=2)+"\n")
    print(json.dumps({k:v for k,v in data.items() if k!="rows"}, indent=2))

if __name__ == "__main__":
    main()
