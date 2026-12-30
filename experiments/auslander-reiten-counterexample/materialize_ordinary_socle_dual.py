"""Materialize the ordinary six-vertex socle dual and its marked right modules."""

import argparse
from collections import defaultdict
from importlib.metadata import version
import json
from pathlib import Path
import platform
import subprocess
import tempfile

import qpa
from sympy import Matrix, SparseMatrix, eye, zeros


def dual_presentation(spec):
    arrows = spec["arrows"]
    words = sorted((a, b) for _, t, a in arrows for s, _, b in arrows if s == t)
    word_index = {word: i for i, word in enumerate(words)}
    rows = spec["relations"]
    matrix = SparseMatrix(
        len(rows),
        len(words),
        {
            (i, word_index[tuple(word)]): coefficient
            for i, row in enumerate(rows)
            for coefficient, word in row
        },
    )
    reduced, pivots = matrix.rref()
    determinant = int(matrix[:, list(pivots)].det(method="domain-ge"))
    if abs(determinant) != 1:
        raise ValueError("the selected path basis is not integral")
    pivot_set = set(pivots)
    relations = []
    for i, (a, b) in enumerate(words):
        if i in pivot_set:
            continue
        terms = [[1, ["d_" + b, "d_" + a]]]
        for row, column in enumerate(pivots):
            coefficient = reduced[row, i]
            if coefficient:
                if coefficient.q != 1:
                    raise ValueError("the integral presentation has a denominator")
                x, y = words[column]
                terms.append([-int(coefficient), ["d_" + y, "d_" + x]])
        relations.append(terms)
    return {
        "vertices": spec["vertices"],
        "arrows": [(t, s, "d_" + name) for s, t, name in arrows],
        "relations": relations,
        "pivot_original_words": [words[i] for i in pivots],
        "pivot_determinant": determinant,
        "socle_path": ["d_linkP1", "d_linkP0"],
    }


def raw_column_actions(half_length):
    period = 2 * half_length + 1
    slots = [[0], list(range(1, period, 2)), list(range(2, period, 2))]

    def blocks(operation):
        return [
            [
                Matrix([[int(operation(x) % period == y) for x in inp] for y in out])
                for inp in slots
            ]
            for out in slots
        ]

    time = blocks(lambda x: x + 1)
    double = blocks(lambda x: 2 * x)
    actions = {"g": eye(1)}
    for name, (i, j) in zip("abcd", [(0, 0), (0, 2), (1, 0), (1, 2)]):
        actions[name] = time[i][j]
    for name, (i, j) in zip("efjk", [(1, 1), (1, 2), (2, 1), (2, 2)]):
        actions[name] = double[i][j]
    for i in range(2):
        for j in range(3):
            actions[f"u{i}{j}"] = time[i][j]
    actions["x"] = actions["a"] * actions["b"]
    actions["y"] = actions["c"] * actions["b"]
    return actions


def marked_matrices(spec, half_length):
    """Use shifted vertex simples and the unit pivots in their Koszul resolutions."""
    vertices, arrows, relations = spec["vertices"], spec["arrows"], spec["relations"]
    ends = {name: (s, t) for s, t, name in arrows}
    raw = raw_column_actions(half_length)

    def rank(vertex):
        return 1 if vertex[0] == "P" else half_length

    def action(name):
        s, t = ends[name]
        if name.startswith("link"):
            return eye(rank(s))
        return raw.get(name.rsplit("_", 1)[0], zeros(rank(t), rank(s)))

    commutation = {}
    for i, row in enumerate(relations):
        if (
            len(row) == 2
            and row[0][0] == 1
            and row[1][0] == -1
            and row[0][1][0].startswith("link")
            and row[1][1][1].startswith("link")
            and row[1][1][0].endswith("_0")
        ):
            commutation[row[1][1][0]] = i
    if len(commutation) != 34:
        raise ValueError("the input does not have the expected link-commutation rows")
    comm_rows = set(commutation.values())
    # A basis slot is one surviving simple-resolution cochain, with its target space.
    slots = defaultdict(list)
    for i, row in enumerate(relations):
        if i not in comm_rows:
            a, b = row[0][1]
            slots[ends[a][0]].append((i, rank(ends[b][1])))
    for s, t, name in arrows:
        if s.endswith("1") and not name.startswith("link"):
            slots[s].append((name, rank(t)))
    for v in vertices:
        if v.endswith("2"):
            slots[v].append(("vertex", rank(v)))
    spans = {}
    dimensions = {}
    for v in vertices:
        offset = 0
        spans[v] = {}
        for key, width in slots[v]:
            spans[v][key] = slice(offset, offset + width)
            offset += width
        dimensions[v] = offset

    matrices = {}
    for v, w, arrow in arrows:
        matrix = zeros(dimensions[v], dimensions[w])
        if v.endswith("1"):
            if arrow.startswith("link"):
                for key, block in spans[v].items():
                    matrix[block, :] = -action(key)
            else:
                matrix[spans[v][arrow], :] = eye(rank(w))
        else:
            # Contract the initial arrow of every displayed relator.
            projected = {}
            for i, row in enumerate(relations):
                first, last = row[0][1]
                if ends[first][0] != v:
                    continue
                value = zeros(rank(ends[last][1]), dimensions[w])
                for coefficient, (a, b) in row:
                    if a == arrow and b in spans[w]:
                        target = spans[w][b]
                        value[:, target] += coefficient * eye(
                            target.stop - target.start
                        )
                projected[i] = value
            # Commutation rows eliminate all degree-one variations at layer zero.
            for i, block in spans[v].items():
                value = projected[i].copy()
                for coefficient, (a, b) in relations[i]:
                    if a in commutation:
                        value += coefficient * action(b) * projected[commutation[a]]
                matrix[block, :] = value
        matrices["d_" + arrow] = matrix.T
    target = matrices["d_linkP1"] * matrices["d_linkP0"]
    wanted = zeros(1, dimensions["P0"])
    wanted[:, spans["P0"][len(relations) - 1]] = -eye(1)
    if target != wanted:
        raise ValueError(
            "the two root links do not give the claimed signed socle inclusion"
        )
    return [dimensions[v] for v in vertices], matrices


def qpa_algebra(spec, characteristic):
    field = qpa.Field.prime(characteristic) if characteristic else qpa.Field.rational()
    paths = qpa.PathAlgebra(field, qpa.Quiver(spec["vertices"], spec["arrows"]))
    relators = []
    for row in spec["relations"]:
        value = paths.zero()
        for coefficient, (a, b) in row:
            path = paths.generator(a) * paths.generator(b)
            value += path.scale_left(field.element(coefficient))
        relators.append(value)
    return paths.quotient(relators)


def sparse(matrices):
    return {
        name: [[i, j, int(c)] for (i, j), c in sorted(matrix.todok().items())]
        for name, matrix in matrices.items()
        if matrix.todok()
    }


def groups_0_1_2(module, syzygy, target):
    return [
        len(module.hom_basis_to(target)),
        int(module.ext1_dimension(target)),
        int(syzygy.ext1_dimension(target)),
    ]


def gap_checks(algebras, marks, output_oracle):
    """Replay dimensions and the small projective-sink tests in original GAP/QPA."""

    def literal(value):
        return json.dumps(value, separators=(",", ":"))

    sidecar = (
        Path(__file__).with_name("verify_six_vertex_odd_cycle_windows.g").resolve()
    )
    commands = [
        f"Read({literal(str(sidecar))});",
        'Print("BACKEND ",GAPInfo.Version," ",PackageInfo("qpa")[1].Version,"\\n");',
    ]
    expected = set()
    for label, spec, dimension in algebras:
        full = label == "full"
        vertices = {v: i for i, v in enumerate(spec["vertices"], 1)}
        names = {a: i for i, (_, _, a) in enumerate(spec["arrows"], 1)}
        arrows = [[vertices[s], vertices[t], a] for s, t, a in spec["arrows"]]
        rows = []
        for row in spec["relations"]:
            words = [[c, names[a], names[b]] for c, (a, b) in row]
            rows.append([arrows[words[0][1] - 1][0], arrows[words[0][2] - 1][1], words])
        vectors = []
        for n in (0, 1, 2, 3):
            if n:
                dims, matrices = marks[n]
                dims = dims.copy()
                if not full:
                    dims[vertices["P0"] - 1] -= 1
            else:
                dims = [int(v == "P0") for v in spec["vertices"]]
                matrices = {}
            data = []
            for s, t, name in spec["arrows"]:
                value = matrices.get(name)
                if value is None:
                    value = zeros(dims[vertices[s] - 1], dims[vertices[t] - 1])
                elif not full and t == "P0":
                    value = value[:, :-1]
                data.append([[int(c) for c in row] for row in value.tolist()])
            vectors.append([dims, data])
        pairs = [[2, 1, 1, 0], [3, 1, 2, 0], [4, 1, 3, 0]]
        for prime in (2, 3):
            commands.append(
                f"SixVertexWindow({literal(label)},{prime},{literal(arrows)},"
                f"{literal(rows)},{literal(vectors)},{literal(pairs)});"
            )
            expected.add(f"DIM {label} {prime} {dimension}")
            for n in (1, 2, 3):
                expected.add(f"PAIR {label} {prime} {n} 0 0 0 1")
    commands.append("QUIT_GAP(0);")
    with tempfile.TemporaryDirectory() as directory:
        script = Path(directory) / "check.g"
        script.write_text("\n".join(commands) + "\n")
        run = subprocess.run(
            ["gap", "-q", "-T", "--quitonbreak", str(script)],
            capture_output=True,
            text=True,
            check=True,
            timeout=240,
        )
    backend = next(
        line for line in run.stdout.splitlines() if line.startswith("BACKEND ")
    )
    results = sorted(
        line for line in run.stdout.splitlines() if line.startswith(("PAIR ", "DIM "))
    )
    if set(results) != expected:
        raise ValueError(f"unexpected GAP output: {run.stdout} {run.stderr}")
    if output_oracle:
        output_oracle.parent.mkdir(parents=True, exist_ok=True)
        output_oracle.write_text("\n".join([backend, *results]) + "\n")
    return {"backend": backend, "projective_sink_checks": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--heights", nargs="+", type=int, default=[1, 2, 3])
    parser.add_argument("--primes", nargs="+", type=int, default=[0, 2, 3])
    parser.add_argument("--ext", action="store_true")
    parser.add_argument("--gap", action="store_true")
    parser.add_argument("--gap-transcript", type=Path)
    parser.add_argument("--write", type=Path, required=True)
    args = parser.parse_args()
    if any(n < 1 for n in args.heights):
        parser.error("all half-lengths must be positive")
    original = json.loads(args.input.read_text())["charts"]["socle"]
    dual = dual_presentation(original)
    memo = {n: marked_matrices(original, n) for n in args.heights}
    out = {
        "qpa": version("qpa-rust"),
        "python": platform.python_version(),
        "characteristics": args.primes,
        "half_lengths": args.heights,
        "conventions": "Right-module matrices use source rows, chronological words, zero-based matrix coordinates.",
        "ordinary_dual": dual,
        "marks": {
            str(n): {"dimension_vector": dims, "integral_actions": sparse(matrices)}
            for n, (dims, matrices) in memo.items()
        },
        "qpa_results": {},
    }
    quotient = {**dual, "relations": [*dual["relations"], [[1, dual["socle_path"]]]]}
    arrow_targets = {arrow: t for _, t, arrow in dual["arrows"]}
    initial_root = dual["vertices"].index("P0")
    algebras = (("full", dual, 145), ("socle_quotient", quotient, 144))
    for p in args.primes:
        field_results = {}
        for label, spec, expected in algebras:
            full = label == "full"
            algebra = qpa_algebra(spec, p)
            dimension = int(algebra.dimension())
            if dimension != expected:
                raise ValueError(f"unexpected rank {dimension}")
            modules = {}
            for n, (dims, matrices) in memo.items():
                vector = dims.copy()
                if not full:
                    vector[initial_root] -= 1
                inputs = []
                for arrow, value in matrices.items():
                    if not full and arrow_targets[arrow] == "P0":
                        value = value[:, :-1]
                    if value.todok():
                        inputs.append(
                            (arrow, [[int(v) for v in r] for r in value.tolist()])
                        )
                module = algebra.module_from_integer_matrices(vector, inputs)
                if module is None:
                    raise ValueError(
                        f"QPA rejected the height-{n} matrices for {label}"
                    )
                modules[n] = module
            results = {"dimension": dimension, "accepted_modules": list(modules)}
            if args.ext:
                groups, sink_groups = [], []
                simple = algebra.module_from_integer_matrices(
                    [int(i == initial_root) for i in range(len(dual["vertices"]))], []
                )
                for n, module in modules.items():
                    syzygy = module.first_syzygy()
                    for m, target in modules.items():
                        dims = groups_0_1_2(module, syzygy, target)
                        predicted = [
                            int(n == m),
                            int(n == m and not full),
                            int(n != m and full),
                        ]
                        if dims != predicted:
                            raise ValueError(
                                f"unexpected Ext for ({label},{p},{n},{m}): {dims}"
                            )
                        groups.append({"from": n, "to": m, "Ext_0_1_2": dims})
                    if full:
                        dims = groups_0_1_2(module, syzygy, simple)
                        if dims != [0, 0, 1]:
                            raise ValueError(f"unexpected Ext into the sink: {dims}")
                        sink_groups.append({"from": n, "Ext_0_1_2": dims})
                results["marked_pairs"] = groups
                if full:
                    results["to_projective_sink"] = sink_groups
            field_results[label] = results
            print(label, p, dimension, "marked modules", list(modules), flush=True)
        out["qpa_results"][str(p)] = field_results
    if args.gap or args.gap_transcript:
        for n in (1, 2, 3):
            if n not in memo:
                memo[n] = marked_matrices(original, n)
        out["gap_qpa"] = gap_checks(algebras, memo, args.gap_transcript)
    args.write.parent.mkdir(parents=True, exist_ok=True)
    args.write.write_text(json.dumps(out, indent=2) + "\n")


if __name__ == "__main__":
    main()
