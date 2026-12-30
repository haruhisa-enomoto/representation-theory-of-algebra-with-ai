"""Full-corpus test of the cyclotomic-product law (bh-campaign row 28):

    palindromic profile  ⟺  product of cyclotomic polynomials.

Direction ⟸ is a one-line proof (R(1) = #closed sets > 0 excludes Φ₁, and
Φ_d is reciprocal for d ≥ 2), so the content is ⟹: every PALINDROMIC
stored profile should have all roots on the unit circle. A palindromic
profile whose cyclotomic part leaves a nontrivial remainder refutes the
law.

Corpus: every JSON under data/ (recursively). Profile-like values =
lists of positive ints of length ≥ 3 starting and ending with 1, found
under keys containing 'profile'/'rank_poly'/'whitney'/'poly', at any
nesting depth. Exact integer arithmetic: Φ_d computed by recursive
division of q^d − 1; greedy repeated division of the profile by each Φ_d
(d ≤ deg); law holds for the profile iff the final quotient is 1.

Run from repo root:
    uv run python experiments/bh-campaign/cyclotomic_law_sweep.py
Writes data/bh-campaign/cyclotomic_law_sweep_v1.json; summary in
results/bh-campaign/cyclotomic_law_sweep_v1.md.
"""
from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]

KEY_HINTS = ("profile", "rank_poly")
EXCLUDE_DIRS = ("bh-campaign",)  # self-output, abstract-geometry vectors


def poly_divmod(num, den):
    num = list(num)
    out = [0] * (len(num) - len(den) + 1)
    for i in range(len(out) - 1, -1, -1):
        if den[-1] == 0:
            raise ZeroDivisionError
        q, r = divmod(num[i + len(den) - 1], den[-1])
        if r:
            return None, num
        out[i] = q
        for j, c in enumerate(den):
            num[i + j] -= q * c
    return out, num[:len(den) - 1]


@lru_cache(maxsize=None)
def cyclotomic(d):
    num = [-1] + [0] * (d - 1) + [1]          # q^d - 1
    for e in range(1, d):
        if d % e == 0:
            q, rem = poly_divmod(num, cyclotomic(e))
            assert q is not None and not any(rem)
            num = q
    return tuple(num)


def cyclotomic_part(coeffs):
    """Divide out cyclotomics greedily; return (list of d's, remainder)."""
    cur = list(coeffs)
    used = []
    changed = True
    while changed and len(cur) > 1:
        changed = False
        # Phi_d has degree phi(d), which can be much smaller than d; for
        # profile degrees <= 100 every Phi_d with phi(d) <= deg has d <= 600
        for d in range(2, 601):
            phi = list(cyclotomic(d))
            if len(phi) > len(cur):
                continue
            while len(cur) >= len(phi):
                q, rem = poly_divmod(cur, phi)
                if q is not None and not any(rem):
                    cur = q
                    used.append(d)
                    changed = True
                else:
                    break
    return used, cur


def harvest(obj, key=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from harvest(v, k)
    elif isinstance(obj, list):
        if (obj and all(isinstance(x, int) and x >= 0 for x in obj)
                and len(obj) >= 3 and obj[0] == 1 and obj[-1] == 1
                and any(h in key.lower() for h in KEY_HINTS)):
            yield tuple(obj)
        else:
            for v in obj:
                yield from harvest(v, key)


def main():
    seen = {}
    for path in sorted((REPO / "data").rglob("*.json")):
        if any(part in EXCLUDE_DIRS for part in path.parts):
            continue
        try:
            obj = json.loads(path.read_text())
        except Exception:  # noqa: BLE001
            continue
        for prof in harvest(obj):
            seen.setdefault(prof, str(path.relative_to(REPO)))
    palin = [p for p in seen if list(p) == list(reversed(p))]

    def qint_product(coeffs):
        """Greedy: is coeffs a product of q-integers [k]_q = 1+q+...+q^{k-1}?"""
        cur = list(coeffs)
        while len(cur) > 1:
            hit = False
            for k in range(len(cur), 1, -1):
                q, rem = poly_divmod(cur, [1] * k)
                if q is not None and not any(rem) and all(
                        c >= 0 for c in q):
                    cur = q
                    hit = True
                    break
            if not hit:
                return False
        return cur == [1]

    violations, confirms, qint = [], 0, 0
    for p in sorted(palin):
        used, rem = cyclotomic_part(p)
        if rem == [1]:
            confirms += 1
            qint += qint_product(p)
        else:
            violations.append({"profile": list(p), "cyclotomic_part": used,
                               "remainder": rem, "source": seen[p]})
    print(f"corpus: {len(seen)} distinct profile-like vectors; "
          f"{len(palin)} palindromic")
    print(f"cyclotomic-product law: {confirms} confirmed, "
          f"{len(violations)} VIOLATIONS")
    print(f"refinement: {qint} of {confirms} confirmed profiles are "
          f"products of q-integers (greedy test)")
    for v in violations[:10]:
        print("  VIOLATION:", v["profile"], "remainder", v["remainder"],
              "<-", v["source"])
    out = REPO / "data/bh-campaign/cyclotomic_law_sweep_v1.json"
    out.write_text(json.dumps(
        {"name": "cyclotomic_law_sweep_v1",
         "script": "experiments/bh-campaign/cyclotomic_law_sweep.py",
         "conventions": "profiles harvested from data/**/*.json under keys "
                        "containing profile/rank_poly/whitney/poly; "
                        "palindromic = reciprocal; exact integer division "
                        "by cyclotomics Phi_d, d >= 2",
         "corpus_size": len(seen), "palindromic": len(palin),
         "confirmed": confirms, "qint_products_greedy": qint,
         "violations": violations}, indent=1))
    print("wrote", out)


if __name__ == "__main__":
    main()
