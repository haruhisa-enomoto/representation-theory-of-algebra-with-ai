"""Scratch: transpose support of pd<=1 coordinate quotients of Auslander algebras.

Build Gamma=End_A(G)^op directly from QPA's complete Hom oracle over GF(2).
For C subset ind(A), I=Gamma e_C Gamma.  If I is projective as a right
module, compute Tr(Gamma/I)=Ext^1_Gamma(Gamma/I,Gamma) from its minimal
projective presentation and record the left vertex support.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from datetime import datetime
from functools import lru_cache
from pathlib import Path

from subcat import faithful_oracle as fo
from subcat import nonsb_op_test as nt


REPO_ROOT = next(
    parent for parent in Path(__file__).resolve().parents
    if (parent / "AGENTS.md").exists()
)
DEFAULT_JSON = REPO_ROOT / "data/op-invariance/coordinate_transpose_support_obstruction.json"
DEFAULT_MD = REPO_ROOT / "results/op-invariance/coordinate_transpose_support_obstruction.md"


class LB:
    def __init__(self):
        self.rows: dict[int, tuple[int, int]] = {}

    def reduce(self, v: int, tag: int = 0) -> tuple[int, int]:
        while v:
            p = v.bit_length() - 1
            if p not in self.rows:
                break
            r, t = self.rows[p]
            v ^= r
            tag ^= t
        return v, tag

    def add(self, v: int, tag: int = 0) -> bool:
        v, tag = self.reduce(v, tag)
        if not v:
            return False
        p = v.bit_length() - 1
        self.rows[p] = (v, tag)
        for q, (r, t) in list(self.rows.items()):
            if q != p and ((r >> p) & 1):
                self.rows[q] = (r ^ v, t ^ tag)
        return True

    def basis(self) -> list[int]:
        return [r for r, _ in self.rows.values()]

    def dim(self) -> int:
        return len(self.rows)


def span(vs=()):
    b = LB()
    for v in vs:
        b.add(v)
    return b


def pack(rows):
    ans = 0
    off = 0
    for row in rows:
        for bit in row:
            if bit:
                ans |= 1 << off
            off += 1
    return ans


def unpack(v, nrows, ncols):
    ans = []
    for _ in range(nrows):
        ans.append(v & ((1 << ncols) - 1))
        v >>= ncols
    return ans


CASES = {
    "A2": {
        "vertices": ["1", "2"],
        "arrows": [("a", "1", "2")],
        "mono": [],
        "bi": [],
    },
    "D4": fo.FL1_CASES["D4_hereditary"],
}


def run_case(label, config):
    status, output = nt.run_gap_program(fo.oracle_program(config), 300)
    assert status == "ok", output[-2000:]
    o = fo.parse_oracle(output)
    dims = o["dimensions"]
    verts = tuple(range(len(dims)))
    n = len(verts)

    @lru_cache(None)
    def hom(s, t):
        rows = o["images"].get((s, t), [])
        return tuple(pack(rows[i:i+dims[s]]) for i in range(0, len(rows), dims[s]))

    def comp(f, s, m, g, t):
        fr = unpack(f, dims[s], dims[m])
        gr = unpack(g, dims[m], dims[t])
        out = []
        for row in fr:
            z = 0
            j = 0
            while row:
                if row & 1:
                    z ^= gr[j]
                row >>= 1
                j += 1
            out.append(z)
        ans = 0
        shift = 0
        for row in out:
            ans |= row << shift
            shift += dims[t]
        return ans

    meta = []
    index = {}
    # For Dynkin A2/D4 over GF(2), the oracle Hom bases themselves are bases.
    for s in verts:
        for t in verts:
            for j, f in enumerate(hom(s, t)):
                index[(s, t, j)] = len(meta)
                meta.append((s, t, j, f))
    D = len(meta)

    def global_pair(s, t, c):
        ans = 0
        j = 0
        while c:
            if c & 1:
                ans ^= 1 << index[(s, t, j)]
            c >>= 1
            j += 1
        return ans

    def local_coord(s, t, f):
        b = LB()
        reps = hom(s, t)
        for j, g in enumerate(reps):
            b.add(g, 1 << j)
        rem, tag = b.reduce(f)
        assert rem == 0
        return tag

    prod = {}
    for a, (s, m, _j, f) in enumerate(meta):
        for b, (m2, t, _k, g) in enumerate(meta):
            if m == m2:
                prod[(a, b)] = global_pair(s, t, local_coord(s, t, comp(f, s, m, g, t)))

    def mul(a, b):
        ans = 0
        aa = a
        while aa:
            ai = aa & -aa
            i = ai.bit_length() - 1
            bb = b
            while bb:
                bj = bb & -bb
                j = bj.bit_length() - 1
                ans ^= prod.get((i, j), 0)
                bb ^= bj
            aa ^= ai
        return ans

    identities = {}
    for x in verts:
        ident = pack([[int(i == j) for j in range(dims[x])] for i in range(dims[x])])
        identities[x] = global_pair(x, x, local_coord(x, x, ident))
    one = 0
    for e in identities.values():
        one ^= e
    for i in range(D):
        assert mul(one, 1 << i) == 1 << i == mul(1 << i, one)

    source_basis = {
        x: [1 << i for i, (s, _t, _j, _f) in enumerate(meta) if s == x]
        for x in verts
    }
    target_basis = {
        x: [1 << i for i, (_s, t, _j, _f) in enumerate(meta) if t == x]
        for x in verts
    }
    rad = [
        1 << i for i, (s, t, _j, _f) in enumerate(meta) if s != t
    ]
    # End(M)=GF(2) in these hereditary Dynkin cases, so there are no diagonal
    # radical directions.

    ideal_atoms = {}
    for u in verts:
        ideal_atoms[u] = span(
            mul(a, b) for a in target_basis[u] for b in source_basis[u]
        )

    ideals = {}
    for mask in range(1 << n):
        I = LB()
        for u in verts:
            if (mask >> u) & 1:
                for z in ideal_atoms[u].basis():
                    I.add(z)
        ideals[mask] = I

    def right_top(I):
        IR = span(mul(i, r) for i in I.basis() for r in rad)
        ans = []
        for x in verts:
            ix = span(i for i in I.basis() if meta[(i & -i).bit_length()-1][1] == x)
            rx = span(i for i in IR.basis() if meta[(i & -i).bit_length()-1][1] == x)
            ans.append(ix.dim() - rx.dim())
        return tuple(ans)

    def left_top(I):
        RI = span(mul(r, i) for r in rad for i in I.basis())
        ans = []
        for x in verts:
            ix = span(i for i in I.basis() if meta[(i & -i).bit_length()-1][0] == x)
            rx = span(i for i in RI.basis() if meta[(i & -i).bit_length()-1][0] == x)
            ans.append(ix.dim() - rx.dim())
        return tuple(ans)

    def right_projective(I):
        top = right_top(I)
        return I.dim() == sum(top[x] * len(source_basis[x]) for x in verts)

    def left_projective(I):
        top = left_top(I)
        return I.dim() == sum(top[x] * len(target_basis[x]) for x in verts)

    # The Hom-category multiplication reconstructed above is opposite to the
    # right-Gamma convention of the campaign notes: quotient closure is the
    # left-projective condition here, and submodule closure the right one.
    qfam = {mask for mask, I in ideals.items() if left_projective(I)}
    sfam = {mask for mask, I in ideals.items() if right_projective(I)}
    if label == "A2":
        assert sorted(qfam) == [0, 2, 4, 5, 6, 7]
        assert sorted(sfam) == [0, 2, 3, 4, 6, 7]

    def transpose_data(mask):
        """Transpose the left coordinate quotient in the reconstructed algebra.

        This is Ext^1_Gamma(Gamma/I,Gamma) in the campaign's opposite/right
        convention.  Return its right support and dimension vector.
        """
        I = ideals[mask]
        survivors = tuple(x for x in verts if not ((mask >> x) & 1))
        # P0=sum_{x survivor} Gamma e_x embeds in Gamma.  Its kernel onto
        # Gamma/I is P0 intersect I, obtained by target-homogeneous pieces.
        K = span(
            z for z in I.basis()
            if meta[(z & -z).bit_length()-1][1] in survivors
        )
        RK = span(mul(r, k) for r in rad for k in K.basis())
        p1gens = []
        for y in verts:
            ky = span(k for k in K.basis() if meta[(k & -k).bit_length()-1][0] == y)
            ry = span(k for k in RK.basis() if meta[(k & -k).bit_length()-1][0] == y)
            q = LB()
            for r in ry.basis():
                q.add(r)
            for g in ky.basis():
                if q.add(g):
                    p1gens.append((y, g))
        # Q-closure says K is projective, so its cover has the same dimension.
        assert K.dim() == sum(len(target_basis[y]) for y, _g in p1gens)

        # Hom(P1,Gamma) has basis (copy d, a in e_y Gamma).  The image of
        # Hom(P0,Gamma) is restriction along P1 -> P0.
        hp1_meta = []
        hp1_lookup = {}
        for d, (y, _g) in enumerate(p1gens):
            for a in source_basis[y]:
                hp1_lookup[(d, a)] = len(hp1_meta)
                hp1_meta.append((d, a, meta[a.bit_length()-1][1]))
        images_by_target = defaultdict(list)
        for x in survivors:
            for a in source_basis[x]:
                z = meta[a.bit_length()-1][1]
                out = 0
                for d, (_y, g) in enumerate(p1gens):
                    val = 0
                    gg = g
                    while gg:
                        bit = gg & -gg
                        bi = bit.bit_length() - 1
                        if meta[bi][1] == x:
                            val ^= mul(bit, a)
                        gg ^= bit
                    while val:
                        bit = val & -val
                        out ^= 1 << hp1_lookup[(d, bit)]
                        val ^= bit
                images_by_target[z].append(out)
        dv = []
        for z in verts:
            total = sum(1 for _d, _a, zz in hp1_meta if zz == z)
            image_dim = span(images_by_target[z]).dim()
            dv.append(total - image_dim)
        support = sum(1 << z for z, d in enumerate(dv) if d)
        return support, tuple(dv), K.dim(), len(p1gens)

    table = []
    fibers = defaultdict(list)
    for mask in sorted(qfam):
        supp, dv, kd, p1 = transpose_data(mask)
        output_killed = ((1 << n) - 1) ^ supp
        fibers[supp].append(mask)
        table.append((mask, supp, supp in sfam, output_killed,
                      output_killed in sfam, dv, kd, p1))

    print(f"CASE {label} n={n} dimGamma={D} Q={len(qfam)} S={len(sfam)}")
    if n <= 3:
        print("q masks", sorted(qfam), "s masks", sorted(sfam))
    print("Q polynomial", dict(sorted(Counter(m.bit_count() for m in qfam).items())))
    print("S polynomial", dict(sorted(Counter(m.bit_count() for m in sfam).items())))
    print("transpose supports", len(fibers), "max fiber", max(map(len, fibers.values())))
    print("support sets in S", sum(row[2] for row in table), "/", len(table))
    print("support-complement outputs in S", sum(row[4] for row in table), "/", len(table))
    print("fiber histogram", dict(sorted(Counter(map(len, fibers.values())).items())))
    for row in table if n <= 3 else table[:12]:
        print("TR", row)
    for row in table:
        if not row[2]:
            print("FIRST SUPPORT NOT S", row)
            break
    for supp, masks in fibers.items():
        if len(masks) > 1:
            print("COLLISION", supp, tuple(masks))

    qpoly = dict(sorted(Counter(m.bit_count() for m in qfam).items()))
    spoly = dict(sorted(Counter(m.bit_count() for m in sfam).items()))
    assert qpoly == spoly
    table_payload = [
        {
            "input_Q_mask": mask,
            "input_rank": mask.bit_count(),
            "transpose_support_mask": supp,
            "transpose_support_one_based": [
                x + 1 for x in verts if (supp >> x) & 1
            ],
            "support_is_S_closed": supp_in_s,
            "support_complement_mask": comp,
            "support_complement_one_based": [
                x + 1 for x in verts if (comp >> x) & 1
            ],
            "support_complement_is_S_closed": comp_in_s,
            "transpose_dimension_vector": list(dv),
            "minimal_syzygy_dimension": kd,
            "minimal_P1_summand_count": p1,
        }
        for mask, supp, supp_in_s, comp, comp_in_s, dv, kd, p1 in table
    ]
    return {
        "case": label,
        "n_indecomposables": n,
        "dim_auslander_algebra": D,
        "module_metadata": [o["metadata"][x] for x in verts],
        "projective_module_indices_one_based": [x + 1 for x in o["projectives"]],
        "injective_module_indices_one_based": [x + 1 for x in o["injectives"]],
        "Q_closed_masks": sorted(qfam),
        "S_closed_masks": sorted(sfam),
        "Q_rank_profile": qpoly,
        "S_rank_profile": spoly,
        "transpose_support_count": len(fibers),
        "max_support_fiber_size": max(map(len, fibers.values())),
        "support_fiber_histogram": dict(
            sorted(Counter(map(len, fibers.values())).items())
        ),
        "support_is_S_closed_count": sum(row[2] for row in table),
        "support_complement_is_S_closed_count": sum(row[4] for row in table),
        "support_fibers": {str(supp): masks for supp, masks in sorted(fibers.items())},
        "first_support_not_S_closed": next(
            (row for row in table_payload if not row["support_is_S_closed"]), None
        ),
        "first_support_complement_not_S_closed": next(
            (
                row for row in table_payload
                if not row["support_complement_is_S_closed"]
            ),
            None,
        ),
        "rows": table_payload,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--markdown", type=Path, default=DEFAULT_MD)
    args = parser.parse_args()
    rows = [run_case(label, config) for label, config in CASES.items()]
    now = datetime.now().astimezone().isoformat(timespec="seconds")
    command = (
        "bash tools/uv-run python "
        "experiments/op-invariance/coordinate_transpose_support_obstruction.py"
    )
    payload = {
        "date": now,
        "field": "GF(2)",
        "module_convention": (
            "Hom-category multiplication reconstructed from right QPA modules; "
            "the campaign's right-Gamma convention is its opposite"
        ),
        "scope": "all quotient-closed coordinate states for hereditary A2 and D4",
        "command": command,
        "construction": (
            "For every Q-closed C, compute a minimal projective presentation "
            "of Gamma/Gamma e_C Gamma and the vertex support of its "
            "Auslander-Bridger transpose Ext^1(-,Gamma)."
        ),
        "cases": rows,
    }
    args.json.parent.mkdir(parents=True, exist_ok=True)
    args.markdown.parent.mkdir(parents=True, exist_ok=True)
    args.json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    a2, d4 = rows
    witness = d4["first_support_not_S_closed"]
    args.markdown.write_text(
        f"""# Coordinate transpose support is not coordinate-preserving

Date: `{now}`

Command: `{command}`

Conventions: all algebras and Hom spaces are over `GF(2)`.  A coordinate
subset `C` denotes the vertices killed in
`Gamma/Gamma e_C Gamma`.  Quotient closure is tested by projectivity of the
corresponding one-sided coordinate ideal; the opposite one-sided test gives
submodule closure.

| case | Q states | S states | distinct transpose supports | supports in S | complements in S | largest fiber |
|---|---:|---:|---:|---:|---:|---:|
| A2 | {len(a2['Q_closed_masks'])} | {len(a2['S_closed_masks'])} | {a2['transpose_support_count']} | {a2['support_is_S_closed_count']} | {a2['support_complement_is_S_closed_count']} | {a2['max_support_fiber_size']} |
| D4 | {len(d4['Q_closed_masks'])} | {len(d4['S_closed_masks'])} | {d4['transpose_support_count']} | {d4['support_is_S_closed_count']} | {d4['support_complement_is_S_closed_count']} | {d4['max_support_fiber_size']} |

## First D4 coordinate failure

The singleton Q-state with mask `{witness['input_Q_mask']}` has

```text
Tr dimension vector = {tuple(witness['transpose_dimension_vector'])}
Tr support          = {tuple(witness['transpose_support_one_based'])}
support complement  = {tuple(witness['support_complement_one_based'])}
```

The support is not submodule-closed.  Concretely it contains D4 module `11`,
of dimension vector `(1,1,0,1)`, but omits its simple submodule `4`.
The support complement also fails the exact left/right projective-ideal test.
Thus neither convention—using the transpose support as the killed set, or
using the annihilator-support quotient which kills its complement—produces a
left-pd-one coordinate quotient for this state.

## Interpretation

Already for A2, six Q-states collapse to two transpose supports, because
transpose discards projective summands.  Recording those summands could label
the fibers, but D4 gives a stronger obstruction: the transpose support itself
usually leaves the S-closed coordinate family (`{d4['support_is_S_closed_count']}`
of `{len(d4['Q_closed_masks'])}` survive).  Therefore support-level
Auslander-Bridger transpose does not give the desired coordinate bijection.
Any repair needs an additional rule that changes support, not merely the
standard transpose and passive bookkeeping of discarded projectives.
""",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
