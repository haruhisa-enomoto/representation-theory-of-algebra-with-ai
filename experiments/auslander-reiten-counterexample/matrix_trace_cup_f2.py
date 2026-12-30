"""Verify a set-theoretic witness, independently generate tree supports, check M4RI ranks."""
import argparse
from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path
import shlex
import subprocess
import tempfile

OUTPUT = Path("data/auslander-reiten-counterexample/matrix_trace_cup_f2.json")
CPP = Path(__file__).with_suffix(".cpp")
# A = (y0, v; yInfinity, e), B = (a_i; y_i), C = (b_i, m_i).
Y = frozenset([0, 2, 7, 8, 9])
TRIPLES = [
    frozenset((2*i+j, 4+3*j+l, 10+2*l+i)) for i, j, l in product(range(2), range(2), range(3))
]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def numeric(vertices):
    return sum(1 << i for i in vertices)


def sorted_masks(family):
    return sorted(map(numeric, family))


def odd_support():
    # Distinct implementation of the tree condition: glue the three
    # incidence edges at each chosen triple and reject any cycle.
    counts = Counter()
    for size in range(1, 8):
        for chosen in combinations(TRIPLES, size):
            cells = [{i} for i in frozenset.union(*chosen)]
            for triple in chosen:
                hit = [c for c in cells if c & triple]
                if len(hit) < 3:
                    break
                cells = [c for c in cells if c not in hit] + [set.union(*hit)]
            else:
                if len(cells) == 1:
                    counts[frozenset(cells[0])] += 1
    return {s for s, n in counts.items() if n % 2}


def witnesses():
    c = [Y - {0} | {1}, Y - {2} | {3}] + [Y - {7+i} | {4+i} for i in range(3)]
    test = []
    for i, j in combinations(range(3), 2):
        pairs = {4+i, 10+2*i, 4+j, 10+2*j}
        test.append(Y | {1} | pairs)
        for h in (i, j):
            test.append(Y | {3} | (pairs - {10+2*h}) | {11+2*h})
    return c, test


def verify_witness(c, test):
    require(len(set(c)) == 5 and all(len(t) == 5 for t in c), "bad cycle support")
    require(len(set(test)) == 9 and all(len(t) == 10 for t in test), "bad functional support")
    outgoing = Counter(t | s for t in TRIPLES for s in c if not t & s)
    incoming = Counter(s - t for s in test for t in TRIPLES if t <= s)
    require(all(v % 2 == 0 for v in outgoing.values()), "nonzero outgoing parity")
    require(all(v % 2 == 0 for v in incoming.values()), "nonzero incoming parity")
    hits = sum(
        1 for t, u in combinations(TRIPLES, 2) for s in c
        if len(t & u) == 1 and not (t | u) & s and t | u | s in test
    )
    require(hits % 2 == 1, "not detected")
    return hits


def rank_table(odd):
    flags = shlex.split(subprocess.check_output(
        ["pkg-config", "--cflags", "--libs", "m4ri"], text=True
    ))
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / "binary_ranks"
        subprocess.run(["g++", "-std=c++20", "-O3", "-o", str(exe), str(CPP), *flags], check=True)
        lines = subprocess.check_output([str(exe)], text=True).splitlines()
    require(list(map(int, lines[0].split())) == sorted_masks(odd), "tree supports disagree")
    return [list(map(int, line.split())) for line in lines[1:]]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--write", action="store_true", help="compute, check and save the certificate")
    group.add_argument("--quick", action="store_true", help="skip the independent rank computation")
    args = parser.parse_args()
    odd = odd_support()
    c, test = witnesses()
    hits = verify_witness(c, test)
    counts = [sum(len(s) == i for s in odd) for i in range(3, 16, 2)]
    require(counts == [12, 24, 64, 144, 180, 48, 4], "unexpected tree counts")
    expected = [[3, 13679, 13679], [5, 13683, 13683], [15, 13683, 13683]]
    if not args.quick:
        require(rank_table(odd) == expected, "unexpected parity ranks")
    cert = dict(
        triples=sorted_masks(TRIPLES), trees_odd=sorted_masks(odd),
        cycle=sorted_masks(c), test=sorted_masks(test), detected_incidence_count=hits,
        ranks_by_cutoff_even_odd=expected,
    )
    if args.write:
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_text(json.dumps(cert, indent=1) + "\n")
    require(json.loads(OUTPUT.read_text()) == cert, "certificate mismatch")
    print(f"Tree supports {counts}, witness hits {hits}.")
    print("Rank table not recomputed." if args.quick else f"M4RI ranks {expected}.")


if __name__ == "__main__":
    main()
