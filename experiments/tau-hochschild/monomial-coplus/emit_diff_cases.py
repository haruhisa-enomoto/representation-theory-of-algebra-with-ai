"""Emit random monomial-algebra differential test cases for the QPA harness.

For each admissible random monomial algebra, writes the nonzero values of
dim Ext^n(S_x, S_y) for n <= DEGREE computed from the Bardzell chain
automaton (search.py), in both the direct (left-module) convention and the
opposite-algebra convention (arrows and relations reversed), which is the
prediction for QPA's right-module resolutions of simples over the original
presentation.  The Rust harness (qpa-ext-diff) recomputes the table with the
source-faithful QPA crates and reports which convention matches.

Case format (plain text, one token stream per line):

  CASE <id>
  V <num_vertices>
  ARROWS <src>-<tgt> ...          (arrow index = position, 0-based)
  RELS <a>.<b>...<c> ...          (each relation a dot-joined arrow list)
  DIRECT <x> <n> <y> <dim>        (repeated; left-convention table)
  OP <x> <n> <y> <dim>            (repeated; op-convention table)
  END
"""

import random
import sys

from search import MonomialAlgebra, Quiver, all_paths, antichain, ext_dims, is_admissible

DEGREE = 8


def reversed_algebra(alg: MonomialAlgebra) -> MonomialAlgebra:
    Q = alg.quiver
    rev_arrows = tuple((t, s) for (s, t) in Q.arrows)
    rev_quiver = Quiver(Q.num_vertices, rev_arrows)
    rev_rels = tuple(tuple(reversed(r)) for r in alg.relations)
    return MonomialAlgebra(rev_quiver, rev_rels)


def table(alg: MonomialAlgebra):
    rows = []
    for x in range(alg.quiver.num_vertices):
        dims = ext_dims(alg, x, DEGREE)
        for n, per_y in enumerate(dims):
            for y, d in sorted(per_y.items()):
                rows.append((x, n, y, d))
    return rows


def main() -> None:
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    rng = random.Random(seed)
    emitted = 0
    while emitted < count:
        nv = rng.choice([2, 2, 3, 3, 4])
        pairs = [(s, t) for s in range(nv) for t in range(nv) if s != t]
        arrows = []
        for p in pairs:
            arrows.extend([p] * rng.choice([0, 0, 1, 1, 2]))
        if not (2 <= len(arrows) <= 5):
            continue
        quiver = Quiver(nv, tuple(arrows))
        cands = all_paths(quiver, 2, 4)
        if not cands:
            continue
        size = rng.randint(1, min(4, len(cands)))
        rels = tuple(sorted(rng.sample(cands, size)))
        if not antichain(rels):
            continue
        alg = MonomialAlgebra(quiver, rels)
        if alg.check_valid() is not None or not is_admissible(alg):
            continue
        emitted += 1
        print(f"CASE {emitted}")
        print(f"V {nv}")
        print("ARROWS " + " ".join(f"{s}-{t}" for s, t in arrows))
        print("RELS " + " ".join(".".join(map(str, r)) for r in rels))
        for x, n, y, d in table(alg):
            print(f"DIRECT {x} {n} {y} {d}")
        for x, n, y, d in table(reversed_algebra(alg)):
            print(f"OP {x} {n} {y} {d}")
        print("END")


if __name__ == "__main__":
    main()
