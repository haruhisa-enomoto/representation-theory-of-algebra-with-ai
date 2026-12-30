"""Finite diagnostics for FDA23-045; beam signatures do not certify isomorphism.

Examples:
  uv run python experiments/fd-atlas-problem-resolution/probe_two_term_mutations.py --mode gates --seeds 12 14 27 --depth 6
  uv run python experiments/fd-atlas-problem-resolution/probe_two_term_mutations.py --mode tree --seeds 27 --depth 3
  uv run python experiments/fd-atlas-problem-resolution/probe_two_term_mutations.py --mode beam --seeds 14 --depth 7 --width 6 --record-limit 49
  uv run python experiments/fd-atlas-problem-resolution/probe_two_term_mutations.py --seed-family shortcut --mode tree --seeds 2 --depth 2
  uv run python experiments/fd-atlas-problem-resolution/probe_two_term_mutations.py --seed-family shortcut --mode word --seeds 2 --word L2 L0 L2 L0
"""

from __future__ import annotations
import argparse
from collections import deque
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import qpa
from lib.two_term_complexes_qpa import (
    projective_left_mutation_map,
    two_term_homotopy_endomorphisms,
)


def make_seed(mask, family="cyclic"):
    if family == "shortcut":
        if mask < 1:
            raise ValueError("The shortcut seed needs at least one shortcut arrow")
        arrows = [("1", "2", "a"), ("2", "3", "b")] + [
            ("1", "3", f"c{j}") for j in range(mask)
        ]
        parent = qpa.PathAlgebra(
            qpa.Field.prime(5), qpa.Quiver(["1", "2", "3"], arrows)
        )
        return parent.quotient([parent.generator("a") * parent.generator("b")])
    arrows = [("1", "2", "a"), ("2", "1", "b"), ("2", "3", "c"), ("3", "2", "d")]
    paths2 = [(x[2], y[2]) for x in arrows for y in arrows if x[1] == y[0]]
    paths3 = [
        (x[2], y[2], z[2])
        for x in arrows
        for y in arrows
        for z in arrows
        if x[1] == y[0] and y[1] == z[0]
    ]
    parent = qpa.PathAlgebra(qpa.Field.prime(5), qpa.Quiver(["1", "2", "3"], arrows))

    def element(word):
        result = parent.generator(word[0])
        for arrow in word[1:]:
            result = result * parent.generator(arrow)
        return result

    return parent.quotient(
        [element(w) for j, w in enumerate(paths2) if mask >> j & 1]
        + [element(w) for w in paths3]
    )


def global_dimension(algebra):
    value = algebra.global_dimension_bounded(16)
    if value is None or not value.isdecimal():
        raise RuntimeError(
            f"Global dimension was not established within the diagnostic bound: {value}"
        )
    return int(value)


def moves(algebra, *, modules_only=False, selected=None):
    for side, host in [("L", algebra), ("R", algebra.opposite())]:
        projectives = host.indecomposable_projectives()
        for i in range(len(projectives)):
            if selected is not None and side + str(i) != selected:
                continue
            approximation = projective_left_mutation_map(host, i)
            kernel = approximation.kernel()
            if any(d for j, d in enumerate(kernel.dimension_vector) if j != i):
                continue
            rest = qpa.MatrixModule.direct_sum(projectives[:i] + projectives[i + 1 :])
            if kernel.is_zero:
                replacement = approximation.cokernel()
                tilting = qpa.MatrixModule.direct_sum([rest, replacement])
                assert tilting.ext1(tilting).dimension == 0
                result = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(
                    projectives[:i] + [replacement] + projectives[i + 1 :]
                )
                assert not result.relations_may_be_incomplete
                new = (result.quotient_algebra or result.path_algebra).opposite()
                kind = "module"
            else:
                if modules_only:
                    continue
                upper = qpa.MatrixModule.direct_sum([approximation.range, rest])
                differential = approximation.compose(upper.direct_sum_inclusions()[0])
                result = two_term_homotopy_endomorphisms(differential)
                ring = result.algebra.as_quiver_algebra().algebra
                new = (ring.quotient_algebra or ring.path_algebra).opposite()
                kind = "complex"
            if side == "R":
                new = new.opposite()
            yield side + str(i), new, global_dimension(new), kind


def extra_gates(algebra):
    result = []
    for side, host in [("L", algebra), ("R", algebra.opposite())]:
        for i in range(host.quiver.number_of_vertices):
            kernel = projective_left_mutation_map(host, i).kernel()
            if not kernel.is_zero and all(
                d == 0 for j, d in enumerate(kernel.dimension_vector) if j != i
            ):
                result.append(
                    {"side": side, "vertex": i, "kernel": kernel.dimension_vector}
                )
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=["beam", "tree", "gates", "word"], required=True)
    parser.add_argument("--seeds", type=int, nargs="+", required=True)
    parser.add_argument("--seed-family", choices=["cyclic", "shortcut"], default="cyclic")
    parser.add_argument("--modules-only", action="store_true")
    parser.add_argument("--depth", type=int)
    parser.add_argument("--word", nargs="+")
    parser.add_argument("--width", type=int, default=6)
    parser.add_argument(
        "--record-limit",
        type=int,
        default=0,
        help="Explicit finite prefix; zero means all records in the selected finite traversal",
    )
    args = parser.parse_args()
    if args.mode == "word":
        if not args.word:
            parser.error("--mode word requires --word")
    elif args.depth is None or args.depth < 0:
        parser.error("traversals require a nonnegative --depth")
    count = 0

    def emit(record):
        nonlocal count
        print(json.dumps(record), flush=True)
        count += 1
        return args.record_limit and count >= args.record_limit

    for seed in args.seeds:
        algebra = make_seed(seed, args.seed_family)
        if args.mode == "word":
            path = ()
            if emit({
                "seed": seed, "seed_family": args.seed_family, "path": path,
                "dim": int(algebra.dimension()), "gldim": global_dimension(algebra),
            }):
                return
            for label in args.word:
                step = next(
                    moves(algebra, modules_only=args.modules_only, selected=label), None
                )
                if step is None:
                    raise RuntimeError(f"Unavailable tilting move {label} after {path}")
                move, algebra, gd, kind = step
                path = path + (move,)
                if emit({
                    "seed": seed, "seed_family": args.seed_family, "path": path,
                    "dim": int(algebra.dimension()), "gldim": gd, "kind": kind,
                }):
                    return
        elif args.mode in ["tree", "gates"]:
            queue = deque([(algebra, ())])
            while queue:
                algebra, path = queue.popleft()
                record = {"seed": seed, "seed_family": args.seed_family, "path": path}
                if args.mode == "gates":
                    record["extra_complex_gates"] = extra_gates(algebra)
                else:
                    record.update(
                        dim=int(algebra.dimension()), gldim=global_dimension(algebra)
                    )
                if emit(record):
                    return
                if len(path) == args.depth:
                    continue
                for move, new, gd, kind in moves(
                    algebra, modules_only=args.mode == "gates" or args.modules_only
                ):
                    queue.append((new, path + (move,)))
        else:
            beam = [(algebra, (), global_dimension(algebra))]
            seen = set()
            for _ in range(args.depth):
                candidates = []
                for algebra, path, gd in beam:
                    for move, new, new_gd, kind in moves(
                        algebra, modules_only=args.modules_only
                    ):
                        record = {
                            "seed": seed,
                            "seed_family": args.seed_family,
                            "path": path + (move,),
                            "gldim": new_gd,
                            "dim": int(new.dimension()),
                            "kind": kind,
                        }
                        if emit(record):
                            return
                        cartan = qpa.QuiverAlgebra.from_quotient_algebra(
                            new
                        ).cartan_matrix()
                        # This pruning is deliberately heuristic and may merge distinct algebras.
                        key = (
                            new_gd,
                            int(new.dimension()),
                            tuple(tuple(row) for row in cartan),
                        )
                        if key in seen:
                            continue
                        seen.add(key)
                        candidates.append((new, path + (move,), new_gd))
                beam = sorted(
                    candidates,
                    key=lambda t: (t[2], int(t[0].dimension())),
                    reverse=True,
                )[: args.width]


if __name__ == "__main__":
    main()
