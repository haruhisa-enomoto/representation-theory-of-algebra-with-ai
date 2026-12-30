"""Certify the finite data in Hanson's Hall-injectivity counterexample.

QPA performs all algebra and module operations. Python enumerates subsets of
the complete indecomposable list, torsion intervals, and finite group relations.
The uniform Hall-number identity is proved in the accompanying note; it is
not inferred from a truncation of the completed Hall algebra.
"""

from __future__ import annotations

import argparse
import importlib.metadata
import json
import sys
from datetime import datetime
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.ar_knitting_qpa import knit_indecomposables


NAMES = ("S1", "S2", "P1", "P2")
PRESENTATIONS = {
    "S1": ([1, 0], {}),
    "S2": ([0, 1], {}),
    "P1": ([1, 1], {"a": [[1]], "b": [[0]]}),
    "P2": ([1, 1], {"a": [[0]], "b": [[1]]}),
}
IDENTITY = (0, 1, 2)


def mul(p, q):
    """Permutation multiplication: p after q."""
    return tuple(p[q[i]] for i in range(3))


def inv(p):
    return tuple(p.index(i) for i in range(3))


def reduce_word(word):
    result = []
    for letter in word:
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return result


def inverse_word(word):
    return [-letter for letter in reversed(word)]


def check_field(characteristic):
    field = qpa.Field.prime(characteristic)
    quiver = qpa.Quiver(["1", "2"], [("1", "2", "a"), ("2", "1", "b")])
    path_algebra = qpa.PathAlgebra(field, quiver)
    a, b = [path_algebra.generator(name) for name in "ab"]
    algebra = path_algebra.quotient([a * b, b * a])
    assert algebra.dimension() == "4"
    modules = {
        name: algebra.module_from_integer_matrices(dim, list(matrices.items()))
        for name, (dim, matrices) in PRESENTATIONS.items()
    }
    census = knit_indecomposables(algebra, expected_count=4)
    assert census.complete and census.module_count == 4
    assert all(any(module.isomorphic_to(m) for m in census.modules) for module in modules.values())
    hom = [[len(modules[s].hom_basis_to(modules[t])) for t in NAMES] for s in NAMES]
    ext = [[modules[s].ext1(modules[t]).dimension for t in NAMES] for s in NAMES]
    assert hom == [[1, 0, 0, 1], [0, 1, 1, 0], [1, 0, 1, 1], [0, 1, 1, 1]]
    assert ext == [[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
    projectives = algebra.indecomposable_projectives()
    injectives = algebra.indecomposable_injectives()
    for name in ("P1", "P2"):
        assert any(modules[name].isomorphic_to(m) for m in projectives)
        assert any(modules[name].isomorphic_to(m) for m in injectives)
    f = modules["P1"].hom_basis_to(modules["P2"])[0]
    g = modules["P2"].hom_basis_to(modules["P1"])[0]
    assert f.compose(g).is_zero and g.compose(f).is_zero

    # Torsion classes are precisely left perpendiculars of their right
    # perpendiculars. A complete finite indecomposable census makes this exact.
    subsets = [frozenset(i for i in range(4) if mask & (1 << i)) for mask in range(16)]
    right_perp = lambda indices: frozenset(j for j in range(4) if all(hom[i][j] == 0 for i in indices))
    left_perp = lambda indices: frozenset(i for i in range(4) if all(hom[i][j] == 0 for j in indices))
    torsion = [indices for indices in subsets if left_perp(right_perp(indices)) == indices]
    labelled = {
        "0": frozenset(), "A": frozenset([0]), "B": frozenset([1]),
        "C": frozenset([0, 2]), "D": frozenset([1, 3]), "1": frozenset(range(4)),
    }
    assert set(torsion) == set(labelled.values())
    intervals = [(u, t) for u in labelled for t in labelled if labelled[u] <= labelled[t]]
    assert len(intervals) == 17
    hearts = {(u, t): right_perp(labelled[u]) & labelled[t] for u, t in intervals}
    x, y, p = (1, 0, 2), IDENTITY, (0, 2, 1)
    z = mul(mul(mul(mul(inv(x), y), p), x), inv(y))
    assert z == (2, 1, 0)
    prefix = {"0": IDENTITY, "A": x, "B": y, "C": mul(p, x), "D": mul(z, y), "1": mul(mul(y, p), x)}
    assert prefix["1"] == mul(mul(x, z), y)
    images = {(u, t): mul(prefix[t], inv(prefix[u])) for u, t in intervals}
    # Check every original defining relation, not only a simplified presentation.
    for t in labelled:
        assert images[t, t] == IDENTITY
    chain_count = 0
    for v in labelled:
        for u in labelled:
            for t in labelled:
                if labelled[v] <= labelled[u] <= labelled[t]:
                    assert mul(images[u, t], images[v, u]) == images[v, t]
                    chain_count += 1
    equal_heart_pairs = 0
    for interval in intervals:
        for other in intervals:
            if hearts[interval] == hearts[other]:
                assert images[interval] == images[other]
                equal_heart_pairs += 1
    assert images["A", "C"] == p and images["B", "D"] == z
    commutator = mul(mul(mul(p, z), inv(p)), inv(z))
    assert commutator != IDENTITY
    # Independent group-theoretic check in the free presentation on x,y,p.
    z_word = [-1, 2, 3, 1, -2]
    assert reduce_word([2, 3, 1] + inverse_word([1] + z_word + [2])) == []
    kernel_word = reduce_word([3] + z_word + [-3] + inverse_word(z_word))
    assert len(kernel_word) == 12
    return {
        "field": f"GF({characteristic})", "algebra_dimension": 4,
        "module_order": NAMES, "module_presentations": PRESENTATIONS,
        "complete_indecomposable_count": census.module_count,
        "completeness_basis": census.completeness_basis,
        "hom_dimensions": hom, "ext1_dimensions": ext,
        "projective_injective_bricks": ["P1", "P2"],
        "cross_hom_compositions_zero": True,
        "torsion_classes": {t: [NAMES[i] for i in sorted(s)] for t, s in labelled.items()},
        "intervals": [{"lower": u, "upper": t,
                       "heart": [NAMES[i] for i in sorted(hearts[u, t])],
                       "permutation": images[u, t]} for u, t in intervals],
        "checked_diagonal_relations": 6, "checked_chain_relations": chain_count,
        "checked_equal_heart_ordered_pairs": equal_heart_pairs,
        "commutator_permutation": commutator,
        "commutator_reduced_word_x_y_p": kernel_word,
        "uniform_hall_identity": "[P1^r][P2^s] = q^(r*s)[P1^r direct_sum P2^s] = [P2^s][P1^r], all r,s >= 0; proved in note",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "data/brick-conjectures/hanson-hall-kernel.json")
    parser.add_argument("--verify", type=Path, help="recompute and compare the mathematical certificate")
    args = parser.parse_args()
    evidence = [check_field(p) for p in (2, 3)]
    # JSON normalization permits exact comparison after reading a certificate.
    evidence = json.loads(json.dumps(evidence))
    if args.verify:
        previous = json.loads(args.verify.read_text())
        assert previous["checks"] == evidence
        print(f"Verified {args.verify}: full censuses and every interval relation over GF(2), GF(3)")
        return
    result = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "engine": "qpa Python bindings to the source-faithful Rust QPA port",
        "version": importlib.metadata.version("qpa-rust"),
        "module_side": "right", "path_convention": "traversal order; a*b is 1->2->1",
        "algebra": "k(1 -a-> 2 -b-> 1)/(ab,ba)",
        "source": "arXiv:2508.01040v1, main.tex:1957-1959",
        "scope": "Finite module and group certificates over GF(2), GF(3); the accompanying symbolic proof covers every finite field and all Hall degrees.",
        "checks": evidence,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"Wrote {args.output}: 4 indecomposables, 6 torsion classes, 17 intervals per field; nonidentity commutator {evidence[0]['commutator_permutation']}")


if __name__ == "__main__":
    main()
