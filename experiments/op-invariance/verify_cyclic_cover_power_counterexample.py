"""Verify the covering-power discrepancy by bounded closed-set enumeration.

Reads the reproducible QPA/Horn certificate; uses neither Shannon conditioning
nor the Rust profile counter. This independently checks the combinatorial
count, not the QPA module calculations that supplied the Horn rules.
"""
import json,time
from pathlib import Path

def bounded_profile(n, rules, k):
    unary=[1<<i for i in range(n)]
    for t,ps in enumerate(rules):
        for p in ps:
            if p.bit_count()==1:unary[p.bit_length()-1] |=1<<t
    changed=True
    while changed:
        changed=False
        for i,u in enumerate(unary):
            v=u;b=u
            while b:
                lo=b&-b;b-=lo;v|=unary[lo.bit_length()-1]
            if v!=u:unary[i]=v;changed=True
    collective=[(p,unary[t]) for t,ps in enumerate(rules) for p in ps if p.bit_count()!=1]
    def close(x):
        while True:
            if x.bit_count()>k:return None
            y=x
            for p,t in collective:
                if not p&~x:y|=t
            if y==x:return x
            x=y
    bottom=close(0);seen={bottom};stack=[bottom];counts=[0]*(k+1)
    while stack:
        x=stack.pop();counts[x.bit_count()]+=1
        if x.bit_count()==k:continue
        for u in unary:
            if not u&~x:continue
            y=x|u
            if y.bit_count()>k or y in seen:continue
            y=close(y)
            if y is not None and y not in seen:seen.add(y);stack.append(y)
    return counts

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path,
                        default=Path("data/op-invariance/cyclic_cover_power_probe.json"))
    args = parser.parse_args()
    payload = json.loads(args.input.read_text())
    rows = {r["period"]: r for r in payload["rows"]
            if r["case"] == "preprojective_a4"}
    expected = {1: [1, 4, 12, 30, 66, 126, 223, 360, 546],
                2: [1, 8, 40, 156, 516, 1500, 3938, 9488, 21238]}
    for period in (1, 2):
        row = rows[period]
        assert row["knitting_complete"] and row["indec_count"] == 40 * period
        assert row["split_residue_dimensions"] == [1] * (40 * period)
        for shore in ("q", "s"):
            profile = bounded_profile(row["indec_count"], row["horn_" + shore], 8)
            assert profile == expected[period] == row["profile_" + shore][:9]
        print("period", period, "both shores through rank 8:", expected[period])
    square_coefficient = sum(expected[1][i] * expected[1][8-i] for i in range(9))
    assert square_coefficient == 21240 != expected[2][8]
    print("Covering power refuted: rank 8 is 21238, versus predicted 21240.")
    if 3 in rows:
        row = rows[3]
        assert row["knitting_complete"] and row["indec_count"] == 120
        assert row["split_residue_dimensions"] == [1] * 120
        assert row["profile_q"] == row["profile_s"]
        from subcat.horn_count import _multiply
        p1, p2, p3 = (rows[m]["profile_q"] for m in (1, 2, 3))
        p11 = _multiply(p1, p1)
        e2 = [(a - b) // 2 for a, b in zip(p11, p2)]
        assert all((a - b) % 2 == 0 for a, b in zip(p11, p2))
        p111, p12 = _multiply(p11, p1), _multiply(p1, p2)
        numerator = [a - 3*b + 2*c for a, b, c in zip(p111, p12, p3)]
        assert all(x % 6 == 0 for x in numerator)
        e3 = [x // 6 for x in numerator]
        assert next((i, x) for i, x in enumerate(e2) if x) == (8, 1)
        assert next((i, x) for i, x in enumerate(e3) if x) == (26, 1)
        print("Newton coefficients: e2 starts at q^8; e3 starts at q^26.")
