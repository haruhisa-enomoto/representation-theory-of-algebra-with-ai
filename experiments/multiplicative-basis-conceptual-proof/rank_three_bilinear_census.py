"""Exact zero-one bilinear-form census used in the rank-three criterion.

This performs integer/rational/prime-field matrix arithmetic, not quotient
algebra or module computations. The proof transferring the finite census to
all characteristics is in the accompanying research note.
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, permutations
from math import gcd
from pathlib import Path
import json
import platform


PERMUTATIONS = {
    n: [(p, (-1) ** sum(p[i] > p[j] for i in range(n)
                       for j in range(i + 1, n)))
        for p in permutations(range(n))]
    for n in range(1, 5)
}


def determinant(a):
    total = 0
    for perm, sign in PERMUTATIONS[len(a)]:
        term = sign
        for i, j in enumerate(perm):
            term *= a[i][j]
        total += term
    return total


def adjugate(a):
    n = len(a)
    return [[(-1) ** (i + j) * determinant(
        [[a[r][c] for c in range(n) if c != i]
         for r in range(n) if r != j])
        for j in range(n)] for i in range(n)]


def matrix_rank(a, characteristic):
    p = characteristic
    a = [[x % p if p else Fraction(x) for x in row] for row in a]
    row = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(row, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        inverse = pow(a[row][col], -1, p) if p else 1 / a[row][col]
        a[row] = [(x * inverse) % p if p else x * inverse for x in a[row]]
        for i in range(row + 1, len(a)):
            scale = a[i][col]
            a[i] = [(x - scale * y) % p if p else x - scale * y
                    for x, y in zip(a[i], a[row])]
        row += 1
        if row == len(a):
            break
    return row


def prime_factors(n):
    n = abs(n)
    answer = set()
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            answer.add(divisor)
            n //= divisor
        divisor += 1
    if n > 1:
        answer.add(n)
    return answer


def rank_drop_primes(a, rank):
    if rank == 0:
        return set()
    divisor = 0
    for rows in combinations(range(len(a)), rank):
        for cols in combinations(range(len(a[0])), rank):
            divisor = gcd(divisor, determinant([[a[i][j] for j in cols] for i in rows]))
    assert divisor != 0
    return prime_factors(divisor)


def binary_matrix(mask, size):
    return [[(mask >> (size * i + j)) & 1 for j in range(size)]
            for i in range(size)]


def nonzero(value, p):
    return value % p != 0 if p else value != 0


def ratio(numerator, denominator, p):
    return str(numerator * pow(denominator % p, -1, p) % p) if p else str(Fraction(numerator, denominator))


def signature_three(b, p, bad):
    d = determinant(b)
    if not p:
        bad.update(prime_factors(d))
    if not nonzero(d, p):
        return "singular", None, None
    adj = adjugate(b)
    x = [[sum(adj[i][h] * b[j][h] for h in range(3))
          for j in range(3)] for i in range(3)]
    minus = [[x[i][j] - d * (i == j) for j in range(3)] for i in range(3)]
    plus = [[x[i][j] + d * (i == j) for j in range(3)] for i in range(3)]
    ranks = (matrix_rank(minus, p), matrix_rank(plus, p))
    if not p:
        bad.update(rank_drop_primes(minus, ranks[0]))
        bad.update(rank_drop_primes(plus, ranks[1]))
    key = (ratio(sum(x[i][i] for i in range(3)), d, p), *ranks)
    return "nonsingular", key, {"determinant": d}


def signature_four(b, p, bad):
    d = determinant(b)
    if not p:
        bad.update(prime_factors(d))
    if nonzero(d, p):
        return "rank_four", None, None
    adj = adjugate(b)
    pivot = next(((i, j) for i in range(4) for j in range(4)
                  if nonzero(adj[i][j], p)), None)
    if pivot is None:
        return "rank_at_most_two", None, None
    i, j = pivot
    right = [adj[h][j] for h in range(4)]
    left = adj[i]
    bl = [sum(b[x][y] * left[y] for y in range(4)) for x in range(4)]
    rb = [sum(right[x] * b[x][y] for x in range(4)) for y in range(4)]
    a = sum(right[x] * bl[x] for x in range(4))
    if not p:
        bad.update(prime_factors(adj[i][j]))
        bad.update(prime_factors(a))
    if not nonzero(a, p):
        return "kernel_pairing_zero", None, None
    for u, v in combinations(range(4), 2):
        regular = [[a * b[x][y] - bl[x] * rb[y] for y in (u, v)]
                   for x in (u, v)]
        regular_det = determinant(regular)
        if nonzero(regular_det, p):
            break
    else:
        raise AssertionError("Nonzero kernel pairing has no regular two-dimensional part")
    if not p:
        bad.update(prime_factors(regular_det))
    d00, d01 = regular[0]
    d10, d11 = regular[1]
    trace_numerator = 2 * d00 * d11 - d01 ** 2 - d10 ** 2
    key = (ratio(trace_numerator, regular_det, p),
           not nonzero(d01 - d10, p),
           not nonzero(d00, p) and not nonzero(d11, p)
           and not nonzero(d01 + d10, p))
    return "regular_two", key, {"kernel_pairing": a, "regular_matrix": regular}


def census(size, p):
    classify = signature_three if size == 3 else signature_four
    counts, statuses, witnesses = Counter(), Counter(), {}
    bad = set()
    digest = sha256()
    for mask in range(1 << (size * size)):
        b = binary_matrix(mask, size)
        status, signature, extra = classify(b, p, bad)
        statuses[status] += 1
        digest.update(json.dumps([mask, status, signature], separators=(",", ":")).encode() + b"\n")
        if signature is not None:
            counts[signature] += 1
            witnesses.setdefault(signature, {"mask": mask, "matrix": b, **extra})
    assert sum(statuses.values()) == 1 << (size * size)
    return {"matrix_size": size, "characteristic": p,
            "matrices_checked": sum(statuses.values()), "statuses": dict(statuses),
            "transfer_bad_primes": sorted(bad), "classification_sha256": digest.hexdigest(),
            "classes": [{"signature": list(key), "count": counts[key],
                         "witness": witnesses[key]} for key in sorted(counts)]}


RATIONAL_TRACES = {"-5/2", "-2", "-1", "0", "1", "2", "2/3", "3/2",
                   "3", "4", "5/2", "5/3", "6", "7/3", "7/4", "9/4"}


def expected_signatures(size, p):
    if size == 3:
        if p == 0:
            return {(str(s), 2, 2 if s == -1 else 3) for s in range(-2, 5)} | {("3", 0, 3)}
        if p == 2:
            return {("0", 2, 2), ("1", 0, 0), ("1", 2, 2)}
        answer = {(str(s), 2, 2 if s == p - 1 else 3) for s in range(p)} | {(str(3 % p), 0, 3)}
        if p == 3:
            answer.add(("2", 2, 1))
        return answer
    if p == 0:
        return {(s, s == "2", False) for s in RATIONAL_TRACES} | {("-2", False, True)}
    if p == 2:
        return {("0", True, False), ("0", True, True), ("1", False, False)}
    return {(str(s), s == 2, False) for s in range(p)} | {(str((-2) % p), False, True)}


def check_summary(result):
    for table in result["tables"]:
        size, p = table["matrix_size"], table["characteristic"]
        actual = {tuple(row["signature"]) for row in table["classes"]}
        assert actual == expected_signatures(size, p), (size, p, actual)
        assert set(table["transfer_bad_primes"]) <= {2, 3, 5}
        assert table["matrices_checked"] == 1 << (size * size)
        assert sum(table["statuses"].values()) == table["matrices_checked"]
        classify = signature_three if size == 3 else signature_four
        for row in table["classes"]:
            witness = row["witness"]
            assert witness["matrix"] == binary_matrix(witness["mask"], size)
            _, signature, extra = classify(witness["matrix"], p, set())
            assert signature == tuple(row["signature"])
            assert all(witness[key] == value for key, value in extra.items())
    assert {(t["matrix_size"], t["characteristic"]) for t in result["tables"]} == {
        (n, p) for n in (3, 4) for p in (0, 2, 3, 5)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path)
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    if bool(args.out) == bool(args.verify):
        parser.error("Choose exactly one of --out and --verify")
    if args.verify:
        result = json.loads(args.verify.read_text())
        check_summary(result)
        print("All stated witness signatures and table coverage metadata verified.")
        print("This small check does not repeat or independently certify the exhaustive census.")
        return
    result = {"generated_at": datetime.now(timezone.utc).isoformat(),
              "python_version": platform.python_version(),
              "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
              "arithmetic": "exact integers, fractions.Fraction and prime fields",
              "tables": [census(n, p) for n in (3, 4) for p in (0, 2, 3, 5)]}
    check_summary(result)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2) + "\n")
    for table in result["tables"]:
        print(f"n={table['matrix_size']} char={table['characteristic']}: "
              f"{table['matrices_checked']} matrices, {len(table['classes'])} classes, "
              f"transfer primes {table['transfer_bad_primes']}")
    print(f"Wrote {args.out}")


if __name__ == "__main__":
    main()
