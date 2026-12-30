"""Check the finite ARC multiplication/cochain identities with the QPA engine.

Run with uv run, after the repository's QPA research preflight.  This checks
polynomial identities, not all-degree Ext vanishing.  Every polynomial has
degree at most five; evaluation at an element of degree eight is injective
on this space.  Thus this is an exact polynomial certificate, not sampling.
"""

import argparse
from functools import cache
import hashlib
from itertools import product
import json
from pathlib import Path
import subprocess

import qpa


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    frozen = "adc7f1241b42e322a6451854ab7e4b4c146bf78a"
    head = subprocess.check_output(["git", "-C", str(args.source), "rev-parse", "HEAD"], text=True).strip()
    assert head == frozen, (head, frozen)
    assert not subprocess.check_output(["git", "-C", str(args.source), "status", "--porcelain"], text=True).strip()
    appendix = args.source / "preprints/An-explicit-counterexample-to-the-Auslander-Reiten-conjecture-September-23-2026/build/09-cochain.tex"
    field = qpa.Field.extension(2, 8)
    scalars = [field.element_from_coefficients([(i >> j) & 1 for j in range(8)]) for i in range(256)]
    assert field.degree == 8
    assert field.primitive_element() == scalars[2]
    scalar_algebra = qpa.StructureConstantsAlgebra(field, [[[field.element(1)]]])
    scalar_elements = [scalar_algebra.element([s]) for s in scalars]

    def code(s):
        return sum(int(c) << j for j, c in enumerate(s.coefficients))

    @cache
    def mul(a, b):
        # Multiplication is delegated to QPA even for scalar coefficients.
        return code((scalar_elements[a] * scalar_elements[b]).coordinates[0])

    letters = "exyzuvtjfnEXYZUVTJFN"
    index = {v: i for i, v in enumerate(letters)}
    corners = {v: ij for vs, ij in [("exyz", (0, 0)), ("uv", (0, 1)), ("tj", (1, 0)), ("fn", (1, 1))] for v in vs}
    corners.update({v.upper(): ij[::-1] for v, ij in list(corners.items())})
    table = [[[0] * 20 for _ in letters] for _ in letters]

    def put(a, b, c, coefficient=1):
        table[index[a]][index[b]][index[c]] ^= coefficient

    for a in letters[:10]:
        left, right = corners[a]
        put("ef"[left], a, a)
        if a not in "ef":
            put(a, "ef"[right], a)
    for a, b, terms in [
        ("x", "y", [("z", 2)]), ("y", "x", [("z", 1)]),
        ("x", "u", [("v", 1)]), ("y", "u", [("v", 1)]),
        ("t", "x", [("j", 1)]), ("t", "y", [("j", 4)]),
        ("u", "t", [("y", 1), ("x", 2)]),
        ("v", "t", [("z", 2)]), ("u", "j", [("z", 1)]),
        ("t", "u", [("n", 3)]), ("n", "t", [("j", 2)]),
        ("u", "n", [("v", 1)]),
    ]:
        for c, coefficient in terms:
            put(a, b, c, coefficient)
    for a, b, c in product(range(10), repeat=3):
        table[a][b + 10][c + 10] = table[c][a][b]
        table[b + 10][a][c + 10] = table[a][c][b]
    algebra = qpa.StructureConstantsAlgebra(field, [[[scalars[v] for v in row] for row in plane] for plane in table])
    basis = algebra.basis_elements
    # Obtain all multiplication coefficients from the engine, and check that
    # the submitted complete table was retained verbatim.
    products = [[basis[a] * basis[b] for b in range(20)] for a in range(20)]
    for a, b in product(range(20), repeat=2):
        assert [code(s) for s in products[a][b].coordinates] == table[a][b]
    for a, b, c in product(range(20), repeat=3):
        assert products[a][b] * basis[c] == basis[a] * products[b][c], ("associativity", a, b, c)
    identity = algebra.find_multiplicative_identity()
    assert [code(s) for s in identity.coordinates] == [int(v in "ef") for v in letters]
    assert any(not c.is_zero for c in (products[index["u"]][index["t"]] * products[index["u"]][index["t"]]).coordinates)

    import re
    cochain = {}
    for coefficient, words in re.findall(r"\$(q\^2|q\^3|q|1)\$\s*&\s*\\texttt\{([^}]+)\}", appendix.read_text()):
        coefficient = {"1": 1, "q": 2, "q^2": 4, "q^3": 8}[coefficient]
        for word in words.split():
            a, b, c, v = word
            key = tuple(index[t] for t in (a, b, c))
            assert key not in cochain
            assert corners[a][1] == corners[b][0] and corners[b][1] == corners[c][0]
            assert corners[v] == (corners[a][0], corners[c][1])
            assert sum(t.isupper() for t in (a, b, c)) == 1 + v.isupper()
            cochain[key] = (index[v], coefficient)
    assert len(cochain) == 179
    sparse = [[[(v, c) for v, c in enumerate(row) if c] for row in plane] for plane in table]
    radical = [i for i, v in enumerate(letters) if v not in "ef"]

    def add_scaled(out, terms, coefficient):
        for v, c in terms:
            out[v] ^= mul(c, coefficient)

    def add_p(out, key, coefficient):
        if key in cochain:
            v, c = cochain[key]
            out[v] ^= mul(c, coefficient)

    composable = 0
    for a, b, c, d in product(radical, repeat=4):
        out = [0] * 20
        if (b, c, d) in cochain:
            v, coefficient = cochain[b, c, d]
            add_scaled(out, sparse[a][v], coefficient)
        for x, coefficient in sparse[a][b]:
            add_p(out, (x, c, d), coefficient)
        for x, coefficient in sparse[b][c]:
            add_p(out, (a, x, d), coefficient)
        for x, coefficient in sparse[c][d]:
            add_p(out, (a, b, x), coefficient)
        if (a, b, c) in cochain:
            v, coefficient = cochain[a, b, c]
            add_scaled(out, sparse[v][d], coefficient)
        assert not any(out), ("cocycle", a, b, c, d, out)
        composable += all(corners[letters[x]][1] == corners[letters[y]][0] for x, y in [(a, b), (b, c), (c, d)])
    assert composable == 15250
    gamma = [2 if v in "uvtEXYZUV" else 0 for v in letters]
    for a, b in product(radical, repeat=2):
        out = [[0] * 20, [0] * 20]
        for w in radical:
            if (a, b, w) in cochain:
                v, coefficient = cochain[a, b, w]
                add_scaled(out[int(w >= 10)], sparse[v][(w + 10) % 20], coefficient)
        for v in range(20):
            expected0 = mul(gamma[a] if b >= 10 else 0, table[a][b][v])
            expected1 = mul(gamma[b] ^ gamma[v] ^ (gamma[a] if b < 10 else 0), table[a][b][v])
            assert (out[0][v], out[1][v]) == (expected0, expected1), ("boundary", a, b, v)
    assert (index["t"], index["x"], index["J"]) not in cochain
    assert cochain[index["t"], index["y"], index["J"]] == (index["f"], 8)
    result = {
        "status": "pass", "source_commit": head,
        "appendix_sha256": hashlib.sha256(appendix.read_bytes()).hexdigest(),
        "qpa_version": subprocess.check_output(["uv", "pip", "show", "qpa-rust"], text=True).splitlines()[:2],
        "coefficient_field": "GF(2^8), QPA Conway basis", "conway_polynomial": field.conway_polynomial,
        "certificate_scope": "Polynomial multiplication/cochain identities in F_2[q]; no Ext or module search",
        "degree_bound": 5, "evaluation_element_degree": 8,
        "associativity_triples": 8000, "cochain_entries": len(cochain),
        "cocycle_words": 18**4, "composable_words": composable,
        "boundary_pairs": 18**2, "boundary_coefficient_equations": 2 * 20 * 18**2,
        "weight_and_endpoints": "pass", "unit": "pass", "nonzero_fourth_radical_product": "pass",
        "nonzero_cycle_evaluation": "q^3 f",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
