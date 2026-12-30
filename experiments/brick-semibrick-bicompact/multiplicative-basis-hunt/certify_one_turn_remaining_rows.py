"""Characteristic-zero certificates for the one-turn rows with both endpoint squares nonzero."""

from functools import lru_cache

import numpy as np
import sympy as sp

import certify
import engine
import qpa_bridge
from certify_endpoint_overlap_parameter import parameter_cover
from certify_residual_endpoint_tables import classify_table, emit, verify_rational_table
from certify_uniserial_projective_rows import arrows, image_relations


parameter = sp.Symbol("r")


def matrices(family, r, coefficient=0):
    # E always has its power basis. The basis of H is specified in each case.
    if family == "order-four-start":
        # 1, s, s², s³, t
        c = sp.eye(5)[[0, 1, 2, 3, 4, 3], :]
        d = sp.zeros(5, 6)
        d[0, 4] = d[4, 5] = 1
        d[1, 3] = r
        p = 4
    elif family == "common-square":
        # 1, s, s², t
        c = sp.eye(4)[[0, 1, 2, 3, 2], :]
        d = sp.zeros(4, 5)
        d[0, 3] = d[3, 4] = 1
        d[1, 2] = r
        p = 3
    elif family == "no-t-square-term":
        # 1, s, t, s², t²
        c = sp.zeros(6, 5)
        c[:5, :] = sp.eye(5)[[0, 1, 3, 2, 4], :]
        d = sp.zeros(5, 6)
        d[0, 3] = d[2, 4] = d[4, 5] = 1
        d[1, 2] = r
        d[1, 5] = -coefficient
        p = 3
    elif family in ("independent-squares", "order-four-end"):
        # 1, s, t, s², t², with s²t added for order-four-end
        terminal_four = family == "order-four-end"
        size = 5 + int(terminal_four)
        c = sp.zeros(6, size)
        c[:5, :] = sp.eye(size)[[0, 1, 3, 2, 4], :]
        if terminal_four:
            c[5, 5] = 1
        d = sp.zeros(size, 6)
        d[0, 3] = d[1, 4] = d[2, 4] = d[3, 5] = 1
        d[1, 2] = r
        d[4, 5] = 1 - r
        p = 3
    else:
        raise ValueError(family)

    a = sp.eye(c.rows)[:p, :]
    b = sp.zeros(c.rows, p)
    for j in range(p - 1):
        b[j, j + 1] = 1
    assert d * b == sp.zeros(d.rows, p)
    return a, b, c, d


def rational_image(family, r, coefficient=0):
    a, b, c, d = matrices(family, r, coefficient)
    rational = [np.array(mat, dtype="int64") for mat in (a, b, c, d)]
    q = 4 if family == "order-four-end" else 3
    dimension, relations = image_relations(rational, a.cols, a.rows, d.rows, q)
    algebra, info = qpa_bridge.build(arrows, relations)
    assert info["dim"] == dimension
    verify_rational_table(algebra, relations)
    return algebra


def symbolic_table(family):
    # The blocks use the QPA paths at r=0. Normalizing a coordinate minor
    # gives a polynomial multiplication table, including across its exceptional fiber.
    anchor = rational_image(family, 0)
    arrows_as_matrices = matrices(family, parameter)
    a, _, c, _ = arrows_as_matrices
    dimensions = [a.cols, a.rows, c.cols]

    @lru_cache(None)
    def evaluate(word):
        if word[0] == "e":
            return sp.eye(dimensions[word[1]])
        value = arrows_as_matrices[word[0]]
        for letter in word[1:]:
            value = value * arrows_as_matrices[letter]
        return value

    basis, coordinates = {}, {}
    minors = []
    for pair, paths in anchor.basis.items():
        if not paths:
            basis[pair] = []
            continue
        blocks = [evaluate(path) for path in paths]
        assert all(m.shape == blocks[0].shape for m in blocks)
        raw = sp.Matrix.hstack(*(sp.Matrix(list(m)) for m in blocks))
        pivot = list(raw.subs(parameter, 0).T.rref()[1])
        minor = raw[pivot, :]
        determinant = sp.expand(minor.det())
        allowed = [1, -1]
        if family != "common-square":
            allowed.extend([1 - parameter, parameter - 1])
        assert determinant in allowed
        minors.append([pair, str(determinant)])
        normalized = (raw * minor.inv()).applyfunc(sp.cancel)
        assert all(sp.denom(value) == 1 for value in normalized)
        basis[pair] = [normalized[:, j].reshape(*blocks[0].shape) for j in range(len(paths))]
        coordinates[pair] = pivot

    # All generating arrows and all three idempotents belong to the chosen path spans.
    for i in range(3):
        assert ("e", i) in anchor.basis[i, i]
    for j, (source, target) in enumerate(arrows):
        assert (j,) in anchor.basis[target, source]

    entries = {}
    for (i, j, k), block in anchor.M.items():
        table = np.zeros(block.shape, dtype=object)
        for u, first in enumerate(basis[i, j]):
            for v, second in enumerate(basis[j, k]):
                product = second * first
                if not basis[i, k]:
                    assert product == sp.zeros(*product.shape)
                    continue
                coeff = sp.Matrix(list(product))[coordinates[i, k], :]
                rebuilt = sp.zeros(*product.shape)
                for w, value in enumerate(coeff):
                    value = sp.expand(value)
                    polynomial = sp.Poly(value, parameter)
                    assert polynomial.degree() <= 1 and all(x.is_Integer for x in polynomial.all_coeffs())
                    table[u, v, w] = value
                    rebuilt += value * basis[i, k][w]
                assert (rebuilt - product).applyfunc(sp.expand) == sp.zeros(*product.shape)
        entries[i, j, k] = table

    def fiber(value):
        algebra = engine.Algebra(3, anchor.cartan(), {})
        for key, table in entries.items():
            for index in np.ndindex(table.shape):
                coefficient = int(sp.sympify(table[index]).subs(parameter, value))
                # Each entry of a tested tangent matrix sums at most the dimension
                # of a block times the largest coefficient of the differential.
                assert abs(coefficient) * anchor.total_dim() * (certify.ENTRY + 10) < engine.PR // 2
                algebra.M[key][index] = coefficient % engine.PR
        return algebra

    return anchor, fiber, minors


def run():
    records = []
    cases = [("order-four-start", r, 0) for r in (0, 1)]
    cases += [("no-t-square-term", r, l) for r in (0, 1) for l in (0, 1)]
    cases += [("independent-squares", 1, 0)]
    for spec in cases:
        algebra = rational_image(*spec)
        records.append({"label": spec, "dimension": algebra.total_dim(),
                        **classify_table(algebra, 2031112900)})

    for family in ("common-square", "independent-squares", "order-four-end"):
        anchor, fiber, guards = symbolic_table(family)
        exclusions = [] if family == "common-square" else [1]
        record = {"label": family, "dimension": anchor.total_dim(), "excluded": exclusions,
                  "coordinate_minors": guards}
        if family == "order-four-end":
            weight = (-2, 0, 3)
            width = certify.layout(anchor, weight)[1]
            assert width == 42
            samples = [r for r in range(-21, 23) if r != 1]
            assert len(samples) == width + 1
            pencils = []
            for r in samples:
                proof = certify.pencil(fiber(r), weight, np.random.default_rng(732), 0)
                assert proof["ok"] and proof["nt"] == width
                pencils.append([r, proof])
            record.update(result="missing", weight=weight, pencil_seed=732, pencils=pencils)
        else:
            record.update(parameter_cover(fiber(1), fiber(-1), fiber(0),
                                          trials=48, excluded=exclusions))
        records.append(record)
    emit("one-turn-remaining-endpoint-rows", records)


if __name__ == "__main__":
    run()
