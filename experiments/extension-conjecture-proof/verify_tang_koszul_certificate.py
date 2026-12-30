"""Replay the rational tables of hexagon:2611.01451v1 from its pinned TeX."""

import hashlib
import json
import re
from collections import Counter
from importlib.metadata import version
from pathlib import Path

import qpa
from sympy import Matrix, Rational, zeros

SOURCE = Path(
    "references/items/hexagon/2611.01451v1/source/extension_counterexample.tex"
)
DIGEST = "8f0aafd43a68e124a7b2cc2105b40c654fc8f908f3d824e5fa23883cecde3bb2"
OUTPUT = Path("data/extension-conjecture-proof/tang-koszul-certificate.json")
BASIS = ["1", "x", "z", "y", "xx", "xz", "xy", "zy", "xxz", "xxy", "xzy", "xxzy"]
DEG = {
    word: 2 * word.count("x") + 3 * (word.count("z") + word.count("y"))
    for word in BASIS
}
VERTICES = [1, 3, 5, 6, 8, 9, 11]
SHIFT = {v: i for i, v in enumerate(VERTICES)}


def word(tex):
    return tex.replace("x^{2}", "xx")


def scalar(tex):
    return Rational(re.sub(r"\\frac\{(-?\d+)\}\{(\d+)\}", r"\1/\2", tex))


def terms(expression):
    return re.findall(r"[+-]?[^+-]+", expression)


def factor(coefficient):
    if coefficient in ("", "+"):
        return 1
    if coefficient == "-":
        return -1
    return scalar(coefficient)


def core_table(tex):
    field = qpa.Field.rational()
    path = qpa.PathAlgebra(field, qpa.Quiver(["v"], [("v", "v", a) for a in "xzy"]))
    x, z, y = map(path.generator, "xzy")
    core = path.quotient(
        [
            z * z,
            z * x - x * z,
            y * x - x * y - (x * z).scale_left(field.element(6)),
            y * z + z * y,
            y * y - (z * y).scale_left(field.element(12)),
            x * x * x - z * y,
        ]
    )
    assert int(core.dimension()) == len(BASIS)
    elements = {}
    for name in BASIS:
        element = core.one()
        for letter in name.strip("1"):
            element = element * core.generator(letter)
        elements[name] = element

    products = {}
    tables = tex.split(r"\begin{tabular}{c|cccccc}")[1:]
    assert len(tables) == 2
    for table in tables:
        header, body = table.split(r"\midrule", 1)
        columns = [word(v) for v in re.findall(r"\$([^$]+)\$", header)[1:]]
        for line in body.split(r"\bottomrule", 1)[0].strip().splitlines():
            left, *entries = [word(v) for v in re.findall(r"\$([^$]+)\$", line)]
            for right, entry in zip(columns, entries, strict=True):
                coords = {}
                value = core.zero()
                if entry != "0":
                    for term in terms(entry):
                        coeff, name = re.fullmatch(
                            r"([+-]?\d*)([xzy]+|1)", term
                        ).groups()
                        c = int(factor(coeff))
                        coords[name] = c
                        value = value + elements[name].scale_left(field.element(c))
                assert (elements[left] * elements[right] - value).is_zero, (left, right)
                products[left, right] = coords
    assert len(products) == 144
    return products


def hom_bases(tex, products):
    hom = {}
    hilbert = Counter()
    for a, b, names in re.findall(r"^(\d+)&(\d+)&\$([1xyz^{},2]+)\$\\\\$", tex, re.M):
        a, b = int(a), int(b)
        allowed = [word(v) for v in names.split(",")]
        candidates = [v for v in BASIS if DEG[v] < b]
        constraints = [(h, out) for h in BASIS if DEG[h] >= a for out in candidates]
        mat = Matrix(
            len(constraints),
            len(candidates),
            lambda i, j: products[candidates[j], constraints[i][0]].get(
                constraints[i][1], 0
            ),
        )
        assert all(mat[:, candidates.index(m)].is_zero_matrix for m in allowed)
        assert len(set(allowed)) == len(candidates) - mat.rank(), (a, b)
        hom[a, b] = allowed
        hilbert.update(DEG[m] + SHIFT[a] - SHIFT[b] for m in allowed)
    assert len(hom) == 49
    assert sorted(hilbert) == list(range(11))
    assert [hilbert[i] for i in range(11)] == [7, 24, 39, 43, 40, 35, 28, 20, 11, 4, 1]
    return hom, hilbert


def read_arrows(tex):
    arrows = {}
    for i, a, b, m in re.findall(
        r"\$v_\{(\d+)\}\$&\$(\d+)\\to(\d+)\$&\$([^$]+)\$",
        re.sub(r"v_(\d)(?!\d)", r"v_{\1}", tex),
    ):
        arrows[int(i)] = int(a), int(b), word(m.replace("x^2", "xx"))
    assert len(arrows) == 24
    return arrows


def check_presentation(tex, hom, products, arrows):
    """Compare the 39 relation rows to the three transposed structure maps."""
    rows = {}
    for (a, b), names in hom.items():
        for value in names:
            if DEG[value] + SHIFT[a] - SHIFT[b] == 2:
                rows[a, b, value] = {}
    for i, (mid, b, left) in arrows.items():
        for j, (a, other, right) in arrows.items():
            if other == mid:
                for value, c in products[left, right].items():
                    if DEG[value] < b:
                        rows[a, b, value][f"v{i}v{j}"] = c
    derivatives = {"1": {}, "x": {"z": 1}, "xx": {"xz": 2}, "y": {"xx": -3}, "z": {}}
    for i, (a, b, value) in arrows.items():
        for out, c in derivatives[value].items():
            if DEG[out] < b:
                rows[a, b, out][f"tv{i}"] = (-1) ** SHIFT[b] * c
    for a in VERTICES:
        if DEG["x"] < a:
            rows[a, a, "x"][f"t^2e{a}"] = 1

    expected = list(rows.values())
    given = re.findall(r"^\d+\.&\$(.+?)\$", tex, re.M)
    assert len(given) == len(expected) == 39
    for expr in given:
        row = {}
        for term in terms(re.sub(r"_\{(\d+)\}|_(\d)", lambda m: m[1] or m[2], expr)):
            coeff, monomial = re.fullmatch(r"([+-]?\d*)([vt].*)", term).groups()
            row[monomial] = row.get(monomial, 0) + factor(coeff)
        assert row in expected, expr
        expected.remove(row)
    return len(given)


def read_column(expr):
    for token in (
        r"\begin{aligned}[t]",
        r"\end{aligned}",
        r"\\",
        "&",
        "{}",
        " ",
        r"\bigl",
        r"\bigr",
    ):
        expr = expr.replace(token, "")
    expr = re.sub(r"\\frac\{(-?\d+)\}\{(\d+)\}", r"\1/\2", expr)
    pattern = r"([+-]?[\d/]*?)u_\{(\d+)\}(\([^()]+\)|\\alpha_\{\d+\})"
    parts = list(re.finditer(pattern, expr))
    assert "".join(m[0] for m in parts) == expr
    result = []
    for part in parts:
        outer, row, inside = part.groups()
        for term in terms(inside.strip("()")):
            coeff, arrow = re.fullmatch(
                r"([+-]?[\d/]*)\\alpha_\{(\d+)\}", term
            ).groups()
            result.append((int(row) - 1, int(arrow), factor(outer) * factor(coeff)))
    return result


def indices(tex):
    tex = re.sub(
        r"(\d+),\\ldots,(\d+)",
        lambda m: ",".join(map(str, range(int(m[1]), int(m[2]) + 1))),
        tex,
    )
    return [int(v) - 1 for v in tex.split(",")]


def minor_specs(tex):
    blocks = {}
    for part in tex.split(r"\subsubsection*{$a=")[1:]:
        a, n = map(int, re.match(r"(\d+)\$, \$n=(\d+)", part).groups())
        for line in part.split(r"\bottomrule", 1)[0].splitlines():
            if not re.match(r"^\$\d+:", line):
                continue
            tags, shape, rows, cols, det = line.split("&")
            sizes = tuple(map(int, re.findall(r"\d+", shape)))
            rows, cols = indices(rows.strip("$")), indices(cols.strip("$"))
            det = scalar(det.split("$")[1])
            assert det and len(rows) == len(cols)
            for q, ends in re.findall(r"(\d+):\\\{([\d,]+)\\\}", tags):
                for end in ends.split(","):
                    key = (a, n, int(q), int(end))
                    assert key not in blocks
                    blocks[key] = sizes, rows, cols, det
    return blocks


def replay(tex, hom, products, arrows):
    minors = minor_specs(tex)
    minor_count = len(minors)
    ranks_by_vertex = {}
    summands = Counter()
    for part in tex.split(r"\subsubsection*{The simple $T_{")[1:]:
        a = int(part.split("}", 1)[0])
        part = part.split(r"\bottomrule\end{longtable}", 1)[0]
        lists = {
            int(n): list(map(int, seq.split(",")))
            for n, seq in re.findall(r"^(\d+)&\$\(([\d,]+)\)\$", part, re.M)
        }
        cols = {
            (int(n), int(j) - 1): read_column(expr)
            for n, j, expr in re.findall(
                r"^(\d+)&(\d+)&\$(.+?)\$\\\\\[2pt\]$", part, re.M
            )
        }
        assert lists[0] == [a]
        summands.update({n: len(vs) for n, vs in lists.items()})
        ranks = [1] + [0] * max(lists)
        for end in VERTICES:
            for q in range(max(lists) + 11):
                target = []
                previous = None
                previous_rank = int(q == 0 and end == a)
                for n, vs in lists.items():
                    basis = [
                        (j, m)
                        for j, v in enumerate(vs)
                        for m in hom[end, v]
                        if DEG[m] + SHIFT[end] - SHIFT[v] == q - n
                    ]
                    if n:
                        mat = zeros(len(target), len(basis))
                        for col, (j, m) in enumerate(basis):
                            for row, alpha, coeff in cols[n, j]:
                                src, dst, left = arrows[alpha]
                                assert (src, dst) == (vs[j], lists[n - 1][row])
                                for value, c in products[left, m].items():
                                    if DEG[value] < dst:
                                        mat[target.index((row, value)), col] += (
                                            coeff * c
                                        )
                        if previous is not None:
                            assert (previous * mat).is_zero_matrix, (a, n, q, end)
                        rank_bound = 0
                        key = (a, n, q, end)
                        if key in minors:
                            shape, rows, columns, det = minors.pop(key)
                            assert (
                                mat.shape == shape
                                and mat.extract(rows, columns).det() == det
                            ), key
                            rank_bound = len(rows)
                        assert previous_rank + rank_bound == len(target), key
                        ranks[n] += rank_bound
                        previous, previous_rank = mat, rank_bound
                    target = basis
                assert previous_rank == len(target), (a, q, end)
        ranks_by_vertex[a] = ranks
    assert not minors and sorted(ranks_by_vertex) == VERTICES
    assert [summands[n] for n in range(5)] == [7, 24, 42, 40, 16]
    return minor_count, ranks_by_vertex, dict(summands)


def main():
    source = SOURCE.read_bytes()
    assert hashlib.sha256(source).hexdigest() == DIGEST
    tex = source.decode()
    products = core_table(tex)
    hom, hilbert = hom_bases(tex, products)
    arrows = read_arrows(tex)
    for a, b, m in arrows.values():
        assert m in hom[a, b] and DEG[m] + SHIFT[a] - SHIFT[b] == 1
    relations = check_presentation(tex, hom, products, arrows)
    minors, ranks, dual = replay(tex, hom, products, arrows)
    record = dict(
        source_sha256=DIGEST,
        field="Q",
        qpa_rust=version("qpa-rust"),
        sympy=version("sympy"),
        core_products=len(products),
        hom_spaces=len(hom),
        host_hilbert=dict(sorted(hilbert.items())),
        resolution_minors=minors,
        presentation_relations=relations,
        ranks_by_simple=ranks,
        quadratic_dual_hilbert=dual,
    )
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record))


if __name__ == "__main__":
    main()
