"""Verify the explicit projective-brick counterexample using QPA operations."""

from __future__ import annotations

import argparse
from importlib.metadata import version
from itertools import combinations
import json
from pathlib import Path

import qpa


def verify(certificate, prime):
    field = qpa.Field.prime(prime)
    quiver = qpa.Quiver(certificate["vertices"], [tuple(a) for a in certificate["arrows"]])
    path_algebra = qpa.PathAlgebra(field, quiver)
    relations = []
    for path in certificate["zero_paths"]:
        value = path_algebra.generator(path[0])
        for arrow in path[1:]:
            value = value * path_algebra.generator(arrow)
        relations.append(value)
    algebra = path_algebra.quotient(relations)
    assert algebra.dimension() == str(certificate["algebra_dimension"])
    spec = certificate["module"]
    module = algebra.module_from_integer_matrices(spec["dimension_vector"], list(spec["matrices"].items()))
    assert len(module.hom_basis_to(module)) == 1
    assert module.isomorphic_to(algebra.indecomposable_projectives()[0])
    pd = [s.projective_dimension(3) for s in algebra.simple_modules()]
    assert pd == certificate["simple_projective_dimensions"]
    subs = module.all_submodules().flattened
    solid = [inc for inc in subs if len(inc.source.hom_basis_to(inc.cokernel())) == 0]
    assert len(solid) == 6
    named = {}
    for name, dv in certificate["proper_solid_cuts"].items():
        matches = [inc for inc in solid if list(inc.source.dimension_vector) == dv]
        assert len(matches) == 1
        named[name] = matches[0]
    names = sorted(named, key=lambda x: named[x].source.dimension)
    hom = {(x, y): len(named[x].source.hom_basis_to(named[y].cokernel()))
           for x, y in combinations(names, 2)}
    faces = []
    for mask in range(1 << len(names)):
        flag = tuple(x for i, x in enumerate(names) if mask >> i & 1)
        if all(hom[x, y] == 0 for x, y in combinations(flag, 2)):
            faces.append(flag)
    face_sets = {frozenset(f) for f in faces}
    facets = {f for f in face_sets if not any(f | {v} in face_sets for v in names if v not in f)}
    assert facets == {frozenset(f) for f in certificate["facets"]}

    def homogeneous(factor):
        # Old-vertex factors are type A2 modules, whose bricks are rigid.
        # Factors containing the new vertex are cyclic brick quotients of P.
        pieces = factor.decompose()
        return bool(pieces) and len(pieces[0].hom_basis_to(pieces[0])) == 1 and all(
            x.isomorphic_to(pieces[0]) for x in pieces[1:])

    homogeneous_intervals = {}
    for right in names:
        target = named[right].source
        homogeneous_intervals["zero", right] = homogeneous(target)
        target_subs = target.all_submodules().flattened
        for left in names:
            if (left, right) not in hom or hom[left, right] != 0:
                continue
            matches = [inc for inc in target_subs if inc.source.isomorphic_to(named[left].source)]
            # A solid submodule of P is unique in its ambient isomorphism class.
            assert len(matches) == 1
            homogeneous_intervals[left, right] = homogeneous(matches[0].cokernel())
    counts = {}
    for flag in faces:
        full = ("zero", *flag)
        if all(homogeneous_intervals[x, y] for x, y in zip(full, full[1:])):
            length = len(flag) + 1
            counts[str(length)] = counts.get(str(length), 0) + 1
        if flag:
            assert len(named[flag[-1]].cokernel().hom_basis_to(named[flag[-1]].cokernel())) == 1
    assert counts == certificate["filtration_length_counts"]
    return {"field": f"GF({prime})", "algebra_dimension": algebra.dimension(),
            "module_end_dimension": 1, "simple_projective_dimensions": pd,
            "submodule_count": len(subs), "proper_solid_cuts": certificate["proper_solid_cuts"],
            "cross_hom_dimensions": [[x, y, d] for (x, y), d in hom.items()],
            "facets": sorted([sorted(f) for f in facets]), "filtration_length_counts": counts}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--certificate", type=Path, default=Path(
        "results/paper-conjecture-resolutions/nonpure-projective-brick-certificate.json"))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    certificate = json.loads(args.certificate.read_text())
    payload = {"engine": "QPA Rust Python binding", "version": version("qpa-rust"),
               "conventions": "right modules, row matrices, traversal-order paths",
               "certificate": str(args.certificate),
               "cases": [verify(certificate, prime) for prime in (2, 3)]}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
