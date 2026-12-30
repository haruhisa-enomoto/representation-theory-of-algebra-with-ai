"""Verify fixed higher symmetric-completion witnesses with the QPA engine.

Run from the repository root with PYTHONPATH=. and uv run.  --write creates
the small local certificate; the default verifies its exact mathematical data.
This is a witness verifier, not a search for algebras.
"""

from __future__ import annotations

import argparse
from importlib.metadata import version
import json
from pathlib import Path

import qpa

from lib.ar_knitting_qpa import knit_indecomposables


DEFAULT = Path("data/reflexive-categories/symmetric-minimum-counterexamples.json")
CASES = ((2, 3), (3, 3), (3, 4))


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def unwrap(algebra):
    return algebra.quotient_algebra or algebra.path_algebra


def ext_profile(module, length):
    projectives = unwrap(module.right_acting_algebra).indecomposable_projectives()
    profile = []
    for _ in range(length):
        profile.append(sum(module.ext1(p).dimension for p in projectives))
        module = module.first_syzygy()
    require(module.is_zero, "Resolution did not terminate at the proved bound")
    return profile


def ordered_projective_lengths(algebra):
    """Order QPA projective dimensions along the unique directed quiver line."""
    vertices = algebra.quiver.vertices
    arrows = algebra.quiver.arrows
    outgoing = {v: [] for v in vertices}
    incoming = {v: 0 for v in vertices}
    for source, target, _ in arrows:
        outgoing[source].append(target)
        incoming[target] += 1
    starts = [v for v in vertices if incoming[v] == 0]
    require(len(starts) == 1, "The Gabriel quiver has no unique source")
    require(all(incoming[v] <= 1 and len(outgoing[v]) <= 1 for v in vertices),
            "The Gabriel quiver is not a directed line")
    ordered = []
    current = starts[0]
    while current is not None:
        require(current not in ordered, "Unexpected quiver cycle")
        ordered.append(current)
        current = outgoing[current][0] if outgoing[current] else None
    require(len(ordered) == len(vertices), "The quiver line omits vertices")
    lengths = {v: p.dimension for v, p in
               zip(vertices, algebra.indecomposable_projectives(), strict=True)}
    return [lengths[v] for v in ordered]


def verify_family(s, n):
    r = n * s + 1
    root = qpa.QuotientAlgebra.truncated(
        qpa.Field.prime(5),
        qpa.Quiver([str(i) for i in range(1, r + 1)],
                   [(str(i), str(i + 1), f"a{i}") for i in range(1, r)]),
        2,
    )
    root_modules = knit_indecomposables(root, expected_count=2 * r - 1)
    require(root_modules.complete, "Root knitting did not exhaust")
    root_labels = {tuple(x.dimension_vector) for x in root_modules.modules}
    grid = {1 + i * s for i in range(n + 1)}
    projectives = root.indecomposable_projectives()
    simples = root.simple_modules()
    output = []
    for mask in range(1 << (n - 1)):
        cover = [i for i in range(1, n) if mask & (1 << (i - 1))]
        selected = sorted({1, r} | {1 + i * s for i in cover})
        summands = projectives + [simples[i - 1] for i in selected if i != r]
        result = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(summands)
        require(not result.relations_may_be_incomplete, "Incomplete End relations")
        # QPA composes maps in traversal order; our End uses ordinary composition.
        algebra = unwrap(result).opposite()
        census = knit_indecomposables(algebra)
        require(census.complete, "Witness knitting did not exhaust")
        reflexives = [x for x in census.modules
                      if x.identity_to_double_star().is_isomorphism]
        labels = [tuple(x.dimension_vector[:r]) for x in reflexives]
        require(len(labels) == len(set(labels)) and set(labels) == root_labels,
                "Reflexive restriction is not a bijection on the known labels")
        records = []
        in_completion = []
        completion_modules = []
        for label, x in sorted(zip(labels, reflexives, strict=True), key=lambda v: v[0]):
            right = ext_profile(x, r - 1)
            left = ext_profile(x.star(), r - 1)
            expected_right = [0] * (r - 1)
            expected_left = [0] * (r - 1)
            if sum(label) == 1:
                j = label.index(1) + 1
                if j not in selected:
                    before = max(i for i in selected if i < j)
                    after = min(i for i in selected if i > j)
                    expected_right[after - j - 1] = 1
                    expected_left[j - before - 1] = 1
                expected_projective = j in selected
            else:
                expected_projective = True
            require(x.is_projective == expected_projective, "Wrong projective label")
            require(right == expected_right and left == expected_left,
                    f"Ext distance formula failed: s={s}, n={n}, T={selected}, {label}")
            included = not any(right[:s - 1] + left[:s - 1])
            if included:
                in_completion.append(list(label))
                completion_modules.append(x)
            records.append({"restriction": list(label), "projective": x.is_projective,
                            "ext_right": right, "ext_dual": left})
        target = sorted(list(v) for v in root_labels
                        if sum(v) == 2 or v.index(1) + 1 in grid)
        passing = all(i in cover or i + 1 in cover for i in range(1, n - 1))
        require((in_completion == target) == passing, "Vertex-cover criterion failed")
        if passing:
            require(all(x.ext1(y).dimension == 0 for x in completion_modules
                        for y in completion_modules),
                    "A passing completion has a nonzero ambient Ext-one group")
        output.append({"cover": cover, "selected_simples": selected,
                       "passing": passing, "simple_count": len(summands),
                       "passing_ambient_ext1_zero": True if passing else None,
                       "algebra_dimension": int(algebra.dimension()),
                       "projective_lengths_along_quiver": ordered_projective_lengths(algebra),
                       "module_count": census.module_count,
                       "reflexive_count": len(reflexives),
                       "completion_count": len(in_completion),
                       "completion_labels": in_completion, "modules": records})
    if n == 3:
        passing = [case for case in output if case["passing"]]
        require([c["simple_count"] for c in passing] == [r + 2, r + 2, r + 3],
                "Wrong three-representative sizes")
        require(passing[0]["projective_lengths_along_quiver"] !=
                passing[1]["projective_lengths_along_quiver"],
                "The two minima have indistinguishable directed-line Kupisch series")
    return {"s": s, "n": n, "r": r, "candidates": output}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", type=Path, default=DEFAULT)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    witnesses = [verify_family(s, n) for s, n in CASES]
    metadata = {"engine": "qpa-rust", "version": version("qpa-rust"),
                "field": "GF(5)", "module_side": "right",
                "endomorphisms": "ordinary composition; opposite of QPA output",
                "path_multiplication": "traversal order", "witnesses": witnesses}
    if args.write:
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(json.dumps(metadata, indent=2) + "\n")
    else:
        saved = json.loads(args.certificate.read_text())
        require(saved["field"] == metadata["field"], "Wrong certificate field")
        require(saved["witnesses"] == witnesses, "Certificate mathematical data differ")
    for family in witnesses:
        cases = family["candidates"]
        print(f"s={family['s']}, n={family['n']}: {len(cases)} candidates checked; "
              f"{sum(c['passing'] for c in cases)} passing")
    print(f"{'Wrote' if args.write else 'Verified'} {args.certificate}")


if __name__ == "__main__":
    main()
