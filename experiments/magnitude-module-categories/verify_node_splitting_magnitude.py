"""Verify the Hom-matrix proof of node-splitting surplus invariance.

Run from the repository root with:
    uv run python experiments/magnitude-module-categories/verify_node_splitting_magnitude.py

All module calculations use QPA. SymPy performs rational matrix arithmetic.
"""

from __future__ import annotations

import argparse
import importlib.metadata
import json
from pathlib import Path
import platform
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib"))

import qpa
import sympy as sp
from ar_knitting_qpa import isomorphism_class_index, knit_indecomposables


def hom_matrix(modules):
    return sp.Matrix([
        [len(source.hom_basis_to(target) or []) for target in modules]
        for source in modules
    ])


def mesh_profile(modules, rank):
    arrows = 0
    for module in modules:
        middle = (module.radical() if module.is_projective
                  else module.almost_split_sequence()[1].source)
        arrows += 0 if middle.is_zero else len(middle.decompose())
    count = len(modules)
    return {"N": count, "arrows": arrows, "E": count - rank,
            "rank": rank, "magnitude": 2 * count - arrows - rank,
            "surplus": 2 * (count - rank) - arrows}


def case(name, vertices, edges, zero_paths, node, expected_b_count,
         expected_a_magnitude):
    field = qpa.Field.prime(5)
    parent = qpa.PathAlgebra(field, qpa.Quiver(vertices, edges))
    relations = []
    for labels in zero_paths:
        relation = parent.generator(labels[0])
        for label in labels[1:]:
            relation = relation * parent.generator(label)
        relations.append(relation)
    algebra = parent.quotient(relations)
    for u, v, first in edges:
        for s, t, second in edges:
            if v == node == s:
                assert (algebra.generator(first) * algebra.generator(second)).is_zero

    # Every relation in these four fixtures passes through the split node.
    assert all(any(edges_by_name(edges)[a][1] == node
                       == edges_by_name(edges)[b][0]
                   for a, b in zip(path, path[1:])) for path in zero_paths)
    incoming, outgoing = node + "_in", node + "_out"
    split_vertices = [v for v in vertices if v != node] + [incoming, outgoing]
    split_edges = [(outgoing if u == node else u,
                    incoming if v == node else v, label) for u, v, label in edges]
    split_algebra = qpa.PathAlgebra(field, qpa.Quiver(split_vertices, split_edges))
    b_knit = knit_indecomposables(split_algebra, expected_count=expected_b_count)
    assert b_knit.exhausted
    b_modules = list(b_knit.modules)
    pos_b = {v: i for i, v in enumerate(split_vertices)}
    pos_a = {v: i for i, v in enumerate(vertices)}
    simple_in = split_algebra.simple_modules()[pos_b[incoming]]
    simple_out = split_algebra.simple_modules()[pos_b[outgoing]]
    ordinary = [m for m in b_modules
                if not m.isomorphic_to(simple_in) and not m.isomorphic_to(simple_out)]

    def restrict(module):
        dims = [module.dimension_vector[pos_b[v]] if v != node else
                module.dimension_vector[pos_b[incoming]] + module.dimension_vector[pos_b[outgoing]]
                for v in vertices]
        matrices = []
        for arrow_index, (u, v, label) in enumerate(edges):
            rows, cols = dims[pos_a[u]], dims[pos_a[v]]
            if not rows or not cols:
                continue
            matrix = [[0 for _ in range(cols)] for _ in range(rows)]
            su, sv, _ = split_edges[arrow_index]
            old_rows = module.dimension_vector[pos_b[su]]
            old_cols = module.dimension_vector[pos_b[sv]]
            row_offset = module.dimension_vector[pos_b[incoming]] if u == node else 0
            for i in range(old_rows):
                for j in range(old_cols):
                    matrix[row_offset + i][j] = module.arrow_matrices[arrow_index][i][j].representative
            matrices.append((label, matrix))
        return algebra.module_from_integer_matrices(dims, matrices)

    a_simple = algebra.simple_modules()[pos_a[node]]
    a_modules = [a_simple] + [restrict(m) for m in ordinary]
    a_knit = knit_indecomposables(algebra, expected_count=expected_b_count - 1)
    assert a_knit.exhausted
    a_catalog = list(a_knit.modules)
    positions = [isomorphism_class_index(a_catalog, m) for m in a_modules]
    assert None not in positions and len(set(positions)) == len(a_catalog)
    b_ordered = [simple_in] + ordinary + [simple_out]
    ha, hb = hom_matrix(a_modules), hom_matrix(b_ordered)
    g = hom_matrix(ordinary)
    a = sp.Matrix([m.dimension_vector[pos_b[outgoing]] for m in ordinary])
    b = sp.Matrix([m.dimension_vector[pos_b[incoming]] for m in ordinary])
    d = len(ordinary)
    expected_ha = sp.ones(1, 1).row_join(b.T).col_join(a.row_join(g + a * b.T))
    expected_hb = sp.ones(1, 1).row_join(b.T).row_join(sp.zeros(1, 1)).col_join(
        sp.zeros(d, 1).row_join(g).row_join(a)).col_join(
        sp.zeros(1, d + 1).row_join(sp.ones(1, 1)))
    assert ha == expected_ha and hb == expected_hb
    assert g.det() != 0
    ones = sp.ones(d, 1)
    common = ((ones - b).T * g.inv() * (ones - a))[0]
    chi_a, chi_b = sum(ha.inv()), sum(hb.inv())
    assert chi_a == 1 + common and chi_b == 2 + common
    assert chi_a == expected_a_magnitude and chi_b == chi_a + 1
    pa, pb = mesh_profile(a_modules, len(vertices)), mesh_profile(b_ordered, len(split_vertices))
    assert pa["magnitude"] == chi_a and pb["magnitude"] == chi_b
    assert pa["arrows"] == pb["arrows"] and pa["surplus"] == pb["surplus"]
    print(name, pa, "split", pb, flush=True)
    return {"name": name, "vertices": vertices, "arrows": edges,
            "zero_paths": zero_paths, "node": node,
            "split_vertices": split_vertices, "split_arrows": split_edges,
            "A": pa, "B": pb, "hom_pairs_checked": len(a_modules)**2 + len(b_ordered)**2,
            "a": list(map(int, a)), "b": list(map(int, b)),
            "G": [[int(g[i, j]) for j in range(d)] for i in range(d)],
            "H_A": [[int(ha[i, j]) for j in range(ha.cols)] for i in range(ha.rows)],
            "H_B": [[int(hb[i, j]) for j in range(hb.cols)] for i in range(hb.rows)],
            "A_dimension_vectors": [list(m.dimension_vector) for m in a_modules],
            "B_dimension_vectors": [list(m.dimension_vector) for m in b_ordered],
            "knitting_exhausted_both": True}


def edges_by_name(edges):
    return {label: (u, v) for u, v, label in edges}


def remaining_core():
    """Check why the earlier Pi(A4)/soc witness survives node splitting."""
    edges = [(str(i), str(i+1), "a"+str(i)) for i in range(1, 4)]
    edges += [(str(i+1), str(i), "b"+str(i)) for i in range(1, 4)]
    parent = qpa.PathAlgebra(qpa.Field.prime(5), qpa.Quiver(["1", "2", "3", "4"], edges))
    def path(labels):
        value = parent.generator(labels[0])
        for label in labels[1:]:
            value *= parent.generator(label)
        return value
    quadratic = [path(["a1", "b1"]), path(["b3", "a3"]),
                 path(["b1", "a1"]) - path(["a2", "b2"]),
                 path(["b2", "a2"]) - path(["a3", "b3"])]
    socle_words = [["a1", "a2", "a3"], ["b1", "a1", "a2"],
                   ["b2", "b1", "a1"], ["b3", "b2", "b1"]]
    algebra = parent.quotient(quadratic + [path(w) for w in socle_words])
    witnesses = {"1": ["b1", "a1"], "2": ["a1", "a2"],
                 "3": ["a2", "a3"], "4": ["a3", "b3"]}
    for vertex, labels in witnesses.items():
        assert edges_by_name(edges)[labels[0]][1] == vertex
        assert not algebra.normal_form(path(labels)).is_zero
    assert algebra.dimension() == "16" and algebra.loewy_length == 3
    assert not any(p.is_injective for p in algebra.indecomposable_projectives())
    assert not algebra.normal_form(path(["b2", "b1"])).is_zero
    assert not algebra.normal_form(path(["b2", "a2"])).is_zero
    print("Remaining core: dimension 16; no nodes; no projective-injectives", flush=True)
    return {"name": "Pi(A4)/soc", "dimension": 16, "loewy_length": 3,
            "nonzero_two_arrow_path_through_each_vertex": witnesses,
            "projective_injectives": 0,
            "arrow_with_two_nonzero_successors": {"arrow": "b2", "successors": ["b1", "a2"]},
            "scope": "presentation and boundary checks; existing full AR census not repeated"}


def thin_geometry_obstruction():
    algebra = qpa.PathAlgebra(qpa.Field.prime(5), qpa.Quiver(
        ["1", "2", "3", "4"], [("1", "4", "a"), ("2", "4", "b"), ("3", "4", "c")]))
    knitting = knit_indecomposables(algebra, expected_count=12)
    assert knitting.exhausted
    modules = list(knitting.modules)
    vectors = [list(m.dimension_vector) for m in modules]
    arrows = []
    for target, module in enumerate(modules):
        middle = (module.radical() if module.is_projective
                  else module.almost_split_sequence()[1].source)
        for summand in ([] if middle.is_zero else middle.decompose()):
            source = isomorphism_class_index(modules, summand)
            assert source is not None
            arrows.append((source, target))
    sources = {vectors.index(v) for v in ([0, 0, 0, 1], [1, 1, 1, 1], [1, 1, 1, 2])}
    support = [(s, t) for s, t in arrows if s in sources]
    assert len(arrows) == 15 and len(support) == 9
    assert len({t for s, t in support}) == 9
    assert not any(t in sources for s, t in support)
    # Arbitrary scalars on these nine arrows, zero elsewhere, kill every
    # length-two path and therefore every admissible relation of Aus(A).
    print("Thin Auslander variety: affine 9-space inside Rep(1), exceeding N-rank=8", flush=True)
    return {"algebra": "hereditary D4 with three arrows into vertex 4", "N": 12,
            "rank": 4, "E": 8, "AR_arrows": arrows, "dimension_vectors": vectors,
            "selected_arrows": support, "affine_subspace_dimension": 9,
            "selected_support_has_no_composable_arrows": True}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="data/magnitude-module-categories/node-splitting-magnitude.json")
    args = parser.parse_args()
    results = [case("dual_numbers", ["x"], [("x", "x", "a")], [["a", "a"]], "x", 3, 1)]
    for r in (2, 3, 4):
        vertices = [str(i) for i in range(r)] + ["z"]
        edges = [(str(i), str((i+1) % r), "a" + str(i)) for i in range(r)] + [("1", "z", "b")]
        results.append(case("cycle_fork_" + str(r), vertices, edges,
                            [["a" + str(r-1), "a0"]], "0",
                            (r+2)*(r+1), 2*r))
    payload = {"schema": 1, "python": platform.python_version(),
               "engine": "QPA Rust Python binding", "qpa_rust_version": importlib.metadata.version("qpa-rust"),
               "sympy_version": sp.__version__, "field": "GF(5)",
               "module_side": "right", "paths": "traversal order",
               "scope": "dual numbers and cycle-fork r=2,3,4; exact uncapped knitting",
               "cases": results, "remaining_core": remaining_core(),
               "thin_geometry_obstruction": thin_geometry_obstruction()}
    output = Path(args.out)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(payload, indent=2) + "\n")
    print("Saved", output)


if __name__ == "__main__":
    main()
