"""Generate the three integral layered quiver presentations and check their ranks with QPA."""

import argparse
from importlib.metadata import version
import json
import subprocess
import tempfile
from pathlib import Path
import platform
import qpa


TYPES = ("P", "B")
SLOTS = ("P", "B", "B")
RANKS = {"common": 680, "full": 651, "socle": 679}


def raw_relations(common):
    paths_by_type = {
        ("P", "P"): ["a", "b0", "m0", "u00"],
        ("P", "B"): ["c", "z", "u", "v", "lo", "li", "u10"],
        ("B", "P"): [
            "b",
            "w",
            "sigma",
            "tau",
            "alpha",
            "beta",
            "mi",
            "u01",
            "u02",
            "x",
        ],
        ("B", "B"): [
            "d",
            "e",
            "f",
            "j",
            "k",
            "qoo",
            "qoi",
            "qio",
            "qii",
            "u11",
            "u12",
            "y",
        ],
    }
    if common:
        paths_by_type["P", "P"].append("g")
    letters = [
        (start, end, name)
        for (start, end), names in paths_by_type.items()
        for name in names
    ]
    ring = qpa.PathAlgebra(qpa.Field.rational(), qpa.Quiver(list(TYPES), letters))
    A = ring.generator
    zero = ring.zero()
    p, b = A("P"), A("B")
    ident = [[p, zero, zero], [zero, b, zero], [zero, zero, b]]

    def product(left, right):
        # QPA concatenates paths left to right. Matrix actions here are on columns.
        return [
            [sum((right[h][j] * left[i][h] for h in range(3)), zero) for j in range(3)]
            for i in range(3)
        ]

    def subtract(left, right):
        return [[left[i][j] - right[i][j] for j in range(3)] for i in range(3)]

    def entries(matrix):
        return [(SLOTS[j], SLOTS[i], matrix[i][j]) for i in range(3) for j in range(3)]

    time = [[A("a"), zero, A("b")], [A("c"), zero, A("d")], [zero, b, zero]]
    double = [[p, zero, zero], [zero, A("e"), A("f")], [zero, A("j"), A("k")]]
    source = [
        [zero, zero, A("w")],
        [A("z"), A("qoo"), A("qoi")],
        [zero, A("qio"), A("qii")],
    ]
    target = [
        [A("b0"), A("sigma"), A("tau")],
        [A("u"), A("qoo"), A("qoi")],
        [A("v"), A("qio"), A("qii")],
    ]
    same = entries(subtract(product(source, time), product(time, target)))
    gates = [
        ("P", "B", A("lo") * A("e") + A("li") * A("f")),
        ("P", "B", A("lo") * A("j") + A("li") * A("k") - A("v")),
        ("B", "P", A("alpha") - A("j") * A("sigma")),
        ("B", "P", A("beta") - A("k") * A("sigma")),
        ("P", "P", A("m0") - A("c") * A("alpha")),
        ("B", "P", A("mi") - A("d") * A("alpha")),
    ]
    lplusm = [
        [A("b0") + A("m0"), A("tau") + A("beta"), A("mi")],
        [A("u") + A("lo"), zero, zero],
        [A("li"), zero, zero],
    ]
    free_u = product(time, subtract(ident, lplusm))
    for i in range(2):
        for j in range(3):
            variable = A(f"u{i}{j}")
            gates.append((SLOTS[j], SLOTS[i], variable - free_u[i][j]))
            free_u[i][j] = variable
    gates.extend(
        [
            ("B", "P", A("x") - A("b") * A("a")),
            ("B", "B", A("y") - A("b") * A("c")),
        ]
    )
    time2 = [
        [A("a") * A("a"), A("b"), A("x")],
        [A("a") * A("c"), A("d"), A("y")],
        [A("c"), zero, A("d")],
    ]
    weighted_double = [row.copy() for row in double]
    if common:
        weighted_double[0][0] = A("g")
    final = entries(subtract(product(weighted_double, free_u), product(time2, double)))
    return letters, same + gates + final


def integer_presentation(common):
    letters, equations = raw_relations(common)
    vertices = [f"{t}{layer}" for layer in range(3) for t in TYPES]
    arrows = [
        (f"{t}{layer}", f"{t}{layer + 1}", f"link{t}{layer}")
        for layer in range(2)
        for t in TYPES
    ]
    for layer in range(2):
        arrows.extend(
            (f"{s}{layer}", f"{t}{layer + 1}", f"{a}_{layer}") for s, t, a in letters
        )
    relations = [
        [(1, [f"link{s}0", f"{a}_1"]), (-1, [f"{a}_0", f"link{t}1"])]
        for s, t, a in letters
    ]
    for source, target, polynomial in equations:
        terms = []
        for path, coeff in polynomial.terms:
            names = [x.name for x in path.walk_or_vertex()]
            if names == [source]:
                word = [f"link{source}0", f"link{source}1"]
            elif len(names) == 1:
                word = [f"{names[0]}_0", f"link{target}1"]
            else:
                assert len(names) == 2
                word = [f"{names[0]}_0", f"{names[1]}_1"]
            assert int(coeff.denominator) == 1
            terms.append((int(coeff.numerator), word))
        relations.append(terms)
    return {"vertices": vertices, "arrows": arrows, "relations": relations}


def specialize(spec, characteristic):
    field = qpa.Field.prime(characteristic) if characteristic else qpa.Field.rational()
    paths = qpa.PathAlgebra(field, qpa.Quiver(spec["vertices"], spec["arrows"]))
    relations = []
    for terms in spec["relations"]:
        polynomial = paths.zero()
        for coefficient, word in terms:
            value = paths.generator(word[0]) * paths.generator(word[1])
            polynomial += value.scale_left(field.element(coefficient))
        relations.append(polynomial)
    return paths.quotient(relations)


def permutation_actions(spec, n):
    from sympy import Matrix, eye, zeros

    positions = [[0], list(range(1, 2 * n + 1, 2)), list(range(2, 2 * n + 1, 2))]
    period = 2 * n + 1

    def block(operation, i, j):
        return Matrix(
            [
                [int(operation(col) % period == row) for col in positions[j]]
                for row in positions[i]
            ]
        )

    def time(i, j):
        return block(lambda a: a + 1, i, j)

    def double(i, j):
        return block(lambda a: 2 * a, i, j)

    actions = {
        "a": time(0, 0),
        "b": time(0, 2),
        "c": time(1, 0),
        "d": time(1, 2),
        "e": double(1, 1),
        "f": double(1, 2),
        "j": double(2, 1),
        "k": double(2, 2),
        "g": eye(1),
    }
    for i in range(2):
        for j in range(3):
            actions[f"u{i}{j}"] = time(i, j)
    actions["x"] = actions["a"] * actions["b"]
    actions["y"] = actions["c"] * actions["b"]
    sizes = {"P": 1, "B": n}
    matrices = []
    for source, target, arrow in spec["arrows"]:
        if arrow.startswith("link"):
            value = eye(sizes[source[0]])
        else:
            base = arrow.rsplit("_", 1)[0]
            value = actions.get(base, zeros(sizes[target[0]], sizes[source[0]]))
        if value != zeros(*value.shape):
            matrices.append(
                (arrow, [[int(v) for v in row] for row in value.T.tolist()])
            )
    return [1, n] * 3, matrices


def permutation_mark(algebra, spec, n):
    dimensions, actions = permutation_actions(spec, n)
    module = algebra.module_from_integer_matrices(dimensions, actions)
    if module is None:
        raise ValueError(f"the height-{n} matrices do not satisfy the presentation")
    return module


def marked_groups(algebra, spec, common, heights):
    marks = {n: permutation_mark(algebra, spec, n) for n in heights}
    result = []
    for n, source in marks.items():
        syzygy = source.first_syzygy()
        for m, target in marks.items():
            dimensions = [
                len(source.hom_basis_to(target)),
                int(source.ext1_dimension(target)),
                int(syzygy.ext1_dimension(target)),
            ]
            expected = [1, int(common), 0] if n == m else [0, 0, int(not common)]
            if dimensions != expected:
                raise ValueError((n, m, dimensions, expected))
            result.append({"from": n, "to": m, "Ext_0_1_2": dimensions})
    return result


def gap_oracle(charts):
    """Check the presentation and its quadratic deformation complex in original GAP/QPA."""

    def gap(value):
        return json.dumps(value, separators=(",", ":"))

    oracle = Path(__file__).with_name("verify_six_vertex_odd_cycle_windows.g").resolve()
    body = [
        f"Read({gap(str(oracle))});",
        'Print("BACKEND ",GAPInfo.Version," ",PackageInfo("qpa")[1].Version,"\\n");',
    ]
    expected = set()
    heights = [1, 2, 4]
    pairs = [(1, 1), (2, 2), (1, 4), (4, 1)]
    for label, spec in charts.items():
        vertices = {name: n for n, name in enumerate(spec["vertices"], start=1)}
        names = {a: n for n, (_, _, a) in enumerate(spec["arrows"], start=1)}
        arrows = [[vertices[s], vertices[t], a] for s, t, a in spec["arrows"]]
        relations = []
        for terms in spec["relations"]:
            words = [[c, names[w[0]], names[w[1]]] for c, w in terms]
            relations.append(
                [arrows[words[0][1] - 1][0], arrows[words[0][2] - 1][1], words]
            )
        marks = []
        for n in heights:
            dims, active = permutation_actions(spec, n)
            actions = dict(active)
            matrices = [
                actions.get(
                    a,
                    [[0] * dims[vertices[t] - 1] for _ in range(dims[vertices[s] - 1])],
                )
                for s, t, a in spec["arrows"]
            ]
            marks.append([dims, matrices])
        lookup = [[heights.index(i) + 1, heights.index(j) + 1, i, j] for i, j in pairs]
        for prime in (2, 3):
            body.append(
                f"SixVertexWindow({gap(label)},{prime},{gap(arrows)},"
                f"{gap(relations)},{gap(marks)},{gap(lookup)});"
            )
            expected.add(f"DIM {label} {prime} " + str(RANKS[label]))
            for i, j in pairs:
                groups = (
                    int(i == j),
                    int(i == j and label == "common"),
                    int(i != j and label != "common"),
                )
                expected.add(
                    f"PAIR {label} {prime} {i} {j} " + " ".join(map(str, groups))
                )
    body.append("QUIT_GAP(0);")
    with tempfile.TemporaryDirectory() as directory:
        check = Path(directory) / "six-vertex-oracle.g"
        check.write_text("\n".join(body) + "\n")
        run = subprocess.run(
            ["gap", "-q", "-T", "--quitonbreak", str(check)],
            capture_output=True,
            text=True,
            timeout=180 * len(charts),
            check=True,
        )
    lines = [
        line for line in run.stdout.splitlines() if line.startswith(("DIM ", "PAIR "))
    ]
    if set(lines) != expected:
        raise ValueError(f"unexpected GAP result {run.stdout} {run.stderr}")
    backend = next(
        line for line in run.stdout.splitlines() if line.startswith("BACKEND ")
    )
    return {"backend": backend, "quadratic_deformation_complex": sorted(lines)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", nargs="*", type=int, default=[0, 2, 3])
    parser.add_argument(
        "--write",
        type=Path,
        help="write the bound quivers and computed results as JSON",
    )
    parser.add_argument(
        "--heights",
        nargs="*",
        type=int,
        default=[1, 2, 3],
        help="compute all ordered marked Ext groups through degree two",
    )
    parser.add_argument(
        "--gap",
        action="store_true",
        help="check the ranks and selected degree 0–2 groups by the quadratic relation complex in GAP over F₂,F₃",
    )
    parser.add_argument(
        "--charts",
        nargs="+",
        choices=tuple(RANKS),
        default=list(RANKS),
        help="restrict a replay to specified finite windows",
    )
    parser.add_argument(
        "--verify-with-gap",
        type=Path,
        metavar="CERTIFICATE",
        help="rerun only the GAP relation-complex check on the saved integral quivers",
    )
    args = parser.parse_args()
    if args.verify_with_gap:
        saved = json.loads(args.verify_with_gap.read_text())
        computed = gap_oracle(saved["charts"])
        expected = saved["gap_qpa"]["quadratic_deformation_complex"]
        if computed["quadratic_deformation_complex"] != expected:
            raise ValueError("saved GAP results differ from the replay")
        print(computed["backend"])
        for line in computed["quadratic_deformation_complex"]:
            print(line)
        return
    if any(n < 1 for n in args.heights):
        parser.error("the selected half-lengths must be positive")
    out = {
        "backend": f"qpa-rust {version('qpa-rust')}",
        "python": platform.python_version(),
        "characteristics": args.primes,
        "half_lengths": args.heights,
        "conventions": "Paths are listed in chronological order. Right-module matrices use source rows; characteristic 0 means Q.",
        "charts": {},
    }
    for label in args.charts:
        common = label == "common"
        expected = RANKS[label]
        spec = integer_presentation(label != "full")
        if label == "socle":
            spec["relations"].append(
                [
                    (1, ["g_0", "linkP1"]),
                    (-1, ["linkP0", "linkP1"]),
                ]
            )
        dimensions = {}
        groups = {}
        for prime in args.primes:
            algebra = specialize(spec, prime)
            dimension = int(algebra.dimension())
            if dimension != expected:
                raise ValueError((label, prime, dimension))
            dimensions[str(prime)] = dimension
            if args.heights:
                groups[str(prime)] = marked_groups(algebra, spec, common, args.heights)
        out["charts"][label] = {
            **spec,
            "field_dimension": dimensions,
            "marked_pairs": groups,
        }
        print(
            label,
            len(spec["vertices"]),
            len(spec["arrows"]),
            len(spec["relations"]),
            dimensions,
            flush=True,
        )
    if args.gap:
        out["gap_qpa"] = gap_oracle(out["charts"])
        print(
            out["gap_qpa"]["backend"],
            len(out["gap_qpa"]["quadratic_deformation_complex"]),
            "checks",
        )
    if args.write:
        args.write.parent.mkdir(parents=True, exist_ok=True)
        args.write.write_text(json.dumps(out, indent=2) + "\n")


if __name__ == "__main__":
    main()
