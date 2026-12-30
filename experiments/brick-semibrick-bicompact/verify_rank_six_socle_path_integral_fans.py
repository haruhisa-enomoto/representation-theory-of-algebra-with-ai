"""Certify complete two-term silting fan coverage by integral presentation matrices."""

from collections import defaultdict
from itertools import combinations_with_replacement
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.integral_two_term_fans import certify_compatible_pairs

from sympy import ZZ
from sympy.polys.matrices import DomainMatrix


OUTPUT_DIR = Path("data/brick-semibrick-bicompact")
VERTICES = "sabcdt"


def extract_cones(example):
    vectors = {int(i): m["dimension_vector"] for i, m in example["modules"].items()}
    cones = []
    facets = defaultdict(list)
    for state in example["signed_states"]:
        normals = [[value if i > 0 else -value for value in vectors[abs(i)]] for i in state]
        inverse, denominator = DomainMatrix.from_list(normals, ZZ).inv_den()
        if abs(denominator) != 1:
            raise ValueError("Proposed cone is not unimodular")
        cone = tuple(tuple(int(x * denominator) for x in row) for row in inverse.transpose().to_list())
        cones.append(cone)
        for j, ray in enumerate(cone):
            facet = tuple(sorted(cone[:j] + cone[j + 1:]))
            facets[facet].append((normals[j], ray))

    for adjacent in facets.values():
        if len(adjacent) != 2:
            raise ValueError("Each facet must have exactly two neighboring bases")
        (normal, _), (_, other_ray) = adjacent
        if sum(x * y for x, y in zip(normal, other_ray, strict=True)) >= 0:
            raise ValueError("Neighbors lie on the same side of their common facet")
    return cones


def path_products(extra_comparison):
    paths = ["sacd", "sbcd"] if extra_comparison else ["sad", "sbcd"]
    chains = [list(map(VERTICES.index, path)) for path in paths + ["abt", "act", "sbt"]]
    return {word for chain in chains for word in combinations_with_replacement(chain, 3)}


def certify(example):
    extra = example["extra_comparison_a_less_than_c"]
    cones = extract_cones(example)
    rays = sorted({g for cone in cones for g in cone})
    index = {g: i for i, g in enumerate(rays)}
    indexed = [[index[g] for g in cone] for cone in cones]
    certificate = certify_compatible_pairs(rays, indexed, path_products(extra), 177 + int(extra))
    if certificate is None:
        raise ValueError("Chosen integral differentials have a nonunit minor")
    ds, minors = certificate
    print(f"Extra comparison {extra}: {len(rays)} rays, {len(cones)} cones, "
          f"{len(minors)} ordered unit-minor checks")
    return {"extra_comparison_a_less_than_c": extra, "rays": rays,
            "differentials": ds, "cones": indexed, "unit_minors": minors}


def main():
    source = OUTPUT_DIR / "rank-six-socle-path-mutations.json"
    target = OUTPUT_DIR / "rank-six-socle-path-integral-fans.json"
    inputs = json.loads(source.read_text())["examples"]
    output = [certify(example) for example in inputs]
    target.write_text(json.dumps(output, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
