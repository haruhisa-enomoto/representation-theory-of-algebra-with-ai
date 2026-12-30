"""Check two incompatible Newton restrictions on the outfork over Q.

Generate: uv run python experiments/wide-sperner/newton_restriction_kernels.py
Verify:   uv run python experiments/wide-sperner/newton_restriction_kernels.py --verify

QPA computes all Hom spaces, DTr modules, rejects, traces and quotients.
The certificate's named reduction table is checked categorically, without
using the fan-localization calculation that found the example.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path

import qpa
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/wide-sperner/newton_restriction_kernels.json"
NAMES = ["1", "2", "3", "4", "a", "b", "c", "f"]
DIMENSIONS = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1],
              [1, 1, 0, 0], [0, 1, 1, 0], [0, 1, 0, 1], [0, 1, 1, 1]]
ARROWS = [(1, 2, "a"), (2, 3, "b"), (2, 4, "c")]
TARGETS = [
    {"generator": "1", "tau": "2", "simples": ["a", "3", "4"],
     "bricks": ["a", "3", "4"],
     "images": [[], [], ["3"], ["4"], ["a"], ["3"], ["4"], ["3", "4"]]},
    {"generator": "b", "tau": "4", "simples": ["1", "3", "c"],
     "bricks": ["1", "3", "c", "f"],
     "images": [["1"], [], ["3"], [], ["1"], [], ["c"], ["f"]]},
]


def build_modules():
    algebra = qpa.QuotientAlgebra.truncated(
        qpa.Field.rational(), qpa.Quiver.indexed(4, ARROWS), 2)
    modules = {}
    for name, dims in zip(NAMES, DIMENSIONS):
        matrices = [(label, [[1]]) for i, j, label in ARROWS if dims[i - 1] and dims[j - 1]]
        modules[name] = algebra.module_from_integer_matrices(dims, matrices)
    return algebra, modules


def named_sum(modules, names):
    if not names:
        return None
    return qpa.MatrixModule.direct_sum([modules[name] for name in names])


def restriction_matrix(target):
    return sp.Matrix([[image.count(b) for image in target["images"]]
                      for b in target["bricks"]])


def make_certificate():
    combined = sp.Matrix.vstack(*(restriction_matrix(t) for t in TARGETS))
    columns = [NAMES.index(b) for b in NAMES if b != "2"]
    minor = combined[:, columns]
    return {
        "schema": "wide-newton-restriction-kernels-v1",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex", "module_field": "Q", "chow_field": "Q",
        "qpa_version": version("qpa-rust"), "sympy_version": sp.__version__,
        "vertices": 4, "arrows": ARROWS, "truncation_length": 2,
        "module_order": NAMES, "module_dimensions": DIMENSIONS,
        "targets": [{**t, "matrix": restriction_matrix(t).tolist()} for t in TARGETS],
        "minor_columns": columns,
        "minor_inverse": [[str(x) for x in row] for row in minor.inv().tolist()],
        "kernel_basis": [[int(name == "2")] for name in NAMES],
        "common_initial_kernel_monomials": ["2", "b"],
        "actual_initial_kernel_monomials": ["2"],
    }


def verify(certificate):
    assert certificate["schema"] == "wide-newton-restriction-kernels-v1"
    assert certificate["module_field"] == certificate["chow_field"] == "Q"
    assert certificate["vertices"] == 4 and certificate["truncation_length"] == 2
    assert certificate["arrows"] == [list(a) for a in ARROWS]
    assert certificate["module_order"] == NAMES
    assert certificate["module_dimensions"] == DIMENSIONS
    _, modules = build_modules()
    assert all(len(m.hom_basis_to(m) or []) == 1 for m in modules.values())
    matrices = []
    kernels = []
    for target, reference in zip(certificate["targets"], TARGETS, strict=True):
        assert {k: target[k] for k in reference} == reference
        generator = modules[target["generator"]]
        tau = generator.d_tr()
        assert tau.isomorphic_to(modules[target["tau"]])
        members = [b for b, B in modules.items()
                   if not generator.hom_basis_to(B) and not B.hom_basis_to(tau)]
        assert set(members) == set(target["bricks"])
        for b in target["simples"]:
            for c in target["simples"]:
                assert len(modules[b].hom_basis_to(modules[c]) or []) == int(b == c)
        for b, expected_names in zip(NAMES, target["images"], strict=True):
            B = modules[b]
            # Reject is not automatically a torsion radical in general.
            # Here we check that its source lies in ^perp(tau generator).
            bar = B.reject_of(tau).source
            assert not bar.hom_basis_to(tau)
            reduced = generator.right_fac_approximation(bar).cokernel()
            assert not generator.hom_basis_to(reduced)
            assert not reduced.hom_basis_to(tau)
            expected = named_sum(modules, expected_names)
            if expected is None:
                assert reduced.is_zero
            else:
                assert reduced.isomorphic_to(expected)
        matrix = restriction_matrix(target)
        assert matrix.tolist() == target["matrix"]
        assert matrix[:, [NAMES.index(b) for b in target["bricks"]]] == sp.eye(matrix.rows)
        assert matrix.rank() == len(target["bricks"])
        matrices.append(matrix)
        kernels.append(set(NAMES) - set(target["bricks"]))
    combined = sp.Matrix.vstack(*matrices)
    inverse = sp.Matrix([[sp.Rational(x) for x in row] for row in certificate["minor_inverse"]])
    minor = combined[:, certificate["minor_columns"]]
    assert minor * inverse == inverse * minor == sp.eye(7)
    kernel = sp.Matrix(certificate["kernel_basis"])
    assert kernel == sp.Matrix([int(b == "2") for b in NAMES])
    assert combined * kernel == sp.zeros(7, 1)
    assert set.intersection(*kernels) == set(certificate["common_initial_kernel_monomials"]) == {"2", "b"}
    assert certificate["actual_initial_kernel_monomials"] == ["2"]
    # The first image of z_b is z_3; the second is zero. Every subsequent
    # restriction to add(S_3) fixes z_3, so these two composites disagree.
    assert matrices[0][:, NAMES.index("b")] == sp.Matrix([0, 1, 0])
    assert matrices[1][:, NAMES.index("b")] == sp.zeros(4, 1)
    print("QPA over Q: all 16 reduction images verified; individual ranks 3 and 4")
    print("Joint rank 7; common kernel Q*z_2; intersection of initial kernels spans z_2,z_b")
    print("The two composites to add(S_3) disagree on z_b")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    if args.verify:
        certificate = json.loads(args.output.read_text())
    else:
        certificate = json.loads(json.dumps(make_certificate(), default=int))
    verify(certificate)
    if not args.verify:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(certificate, indent=2) + "\n")
    contents = args.output.read_bytes()
    print(f"{args.output.relative_to(ROOT)}: {len(contents)} bytes; sha256 {sha256(contents).hexdigest()}")


if __name__ == "__main__":
    main()
