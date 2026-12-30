"""Exact GF(2) stable obstruction for the D4 Ringel-eta witness.

This reconstructs the costable Auslander boundary algebra B from the QPA
oracle, constructs eta(M_U) for U={10,11,12}, and compares its
Ext^1(-,S_i) signature with every column trace module B e_V B t.

The calculation is deliberately independent of dimension-vector projective
bookkeeping: Ext^1 in the first variable is unchanged by adjoining projective
summands.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime
from functools import lru_cache
from pathlib import Path

from subcat import faithful_oracle as fo
from subcat import nonsb_op_test as nt


REPO_ROOT = next(
    parent for parent in Path(__file__).resolve().parents
    if (parent / "AGENTS.md").exists()
)
DEFAULT_JSON = REPO_ROOT / "data/op-invariance/ringel_eta_trace_stable_obstruction.json"
DEFAULT_MD = REPO_ROOT / "results/op-invariance/ringel_eta_trace_stable_obstruction.md"


class LB:
    """Reduced GF(2) linear basis, with optional relation tags."""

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


def span(vs) -> LB:
    b = LB()
    for v in vs:
        b.add(v)
    return b


def pack(rows) -> int:
    ans = 0
    off = 0
    for row in rows:
        for bit in row:
            if bit:
                ans |= 1 << off
            off += 1
    return ans


def unpack(v: int, nrows: int, ncols: int) -> list[int]:
    ans = []
    for _ in range(nrows):
        ans.append(v & ((1 << ncols) - 1))
        v >>= ncols
    return ans


def kernel_columns(columns: list[int]) -> list[int]:
    """Basis of relations among a list of GF(2) column vectors."""
    b = LB()
    ker = []
    for j, c in enumerate(columns):
        rem, rel = b.reduce(c, 1 << j)
        if rem:
            assert b.add(c, 1 << j)
        else:
            ker.append(rel)
    return span(ker).basis()


def quotient_generators(big_basis: list[int], sub_basis: list[int]) -> list[int]:
    """Choose representatives of a basis of big/sub."""
    b = span(sub_basis)
    out = []
    for v in big_basis:
        if b.add(v):
            out.append(v)
    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--markdown", type=Path, default=DEFAULT_MD)
    args = parser.parse_args()
    status, output = nt.run_gap_program(
        fo.oracle_program(fo.FL1_CASES["D4_hereditary"]), 300
    )
    assert status == "ok", output[-1000:]
    oracle = fo.parse_oracle(output)
    dims = oracle["dimensions"]
    injectives = set(oracle["injectives"])
    projectives = set(oracle["projectives"])
    verts = tuple(i for i in range(len(dims)) if i not in injectives)

    @lru_cache(None)
    def hom(s: int, t: int) -> tuple[int, ...]:
        rows = oracle["images"].get((s, t), [])
        return tuple(
            pack(rows[i : i + dims[s]]) for i in range(0, len(rows), dims[s])
        )

    def comp(f: int, s: int, m: int, g: int, t: int) -> int:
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

    @lru_cache(None)
    def factors(s: int, t: int) -> tuple[int, ...]:
        b = LB()
        for ii in injectives:
            for f in hom(s, ii):
                for g in hom(ii, t):
                    b.add(comp(f, s, ii, g, t))
        return tuple(b.basis())

    @lru_cache(None)
    def stable_data(s: int, t: int) -> tuple[tuple[int, ...], LB]:
        b = LB()
        for f in factors(s, t):
            b.add(f, 0)
        reps = []
        for f in hom(s, t):
            if b.add(f, 1 << len(reps)):
                reps.append(f)
        b = LB()
        for f in factors(s, t):
            b.add(f, 0)
        for j, f in enumerate(reps):
            assert b.add(f, 1 << j)
        return tuple(reps), b

    def coord(s: int, t: int, f: int) -> int:
        _reps, b = stable_data(s, t)
        rem, tag = b.reduce(f, 0)
        assert rem == 0
        return tag

    # Homogeneous stable-category algebra basis.
    meta: list[tuple[int, int, int, int]] = []
    index: dict[tuple[int, int, int], int] = {}
    for s in verts:
        for t in verts:
            reps, _ = stable_data(s, t)
            for j, f in enumerate(reps):
                index[(s, t, j)] = len(meta)
                meta.append((s, t, j, f))
    algebra_dim = len(meta)

    def global_pair(s: int, t: int, c: int) -> int:
        ans = 0
        j = 0
        while c:
            if c & 1:
                ans ^= 1 << index[(s, t, j)]
            c >>= 1
            j += 1
        return ans

    prod: dict[tuple[int, int], int] = {}
    for a, (s, m, _j, f) in enumerate(meta):
        for b, (m2, t, _k, g) in enumerate(meta):
            if m == m2:
                prod[(a, b)] = global_pair(s, t, coord(s, t, comp(f, s, m, g, t)))

    def mul(a: int, b: int) -> int:
        ans = 0
        while a:
            ba = a & -a
            i = ba.bit_length() - 1
            bb = b
            while bb:
                bj = bb & -bb
                j = bj.bit_length() - 1
                ans ^= prod.get((i, j), 0)
                bb ^= bj
            a ^= ba
        return ans

    identities: dict[int, int] = {}
    for x in verts:
        ident_rows = [
            [int(i == j) for j in range(dims[x])] for i in range(dims[x])
        ]
        identities[x] = global_pair(x, x, coord(x, x, pack(ident_rows)))
    one = 0
    for x in verts:
        one ^= identities[x]
    for i in range(algebra_dim):
        assert mul(one, 1 << i) == 1 << i
        assert mul(1 << i, one) == 1 << i

    # For this split Dynkin example, each diagonal stable endomorphism algebra
    # has residue GF(2); remove its identity basis direction to obtain rad B.
    radical = []
    for s in verts:
        for t in verts:
            reps, _ = stable_data(s, t)
            if s != t:
                radical.extend(global_pair(s, t, 1 << j) for j in range(len(reps)))
            else:
                ident_rows = [
                    [int(i == j) for j in range(dims[s])] for i in range(dims[s])
                ]
                ident = coord(s, s, pack(ident_rows))
                assert ident.bit_count() == 1
                ibit = ident.bit_length() - 1
                radical.extend(
                    global_pair(s, s, 1 << j)
                    for j in range(len(reps))
                    if j != ibit
                )
    radical = span(radical).basis()

    source_basis = {
        x: [1 << i for i, (s, _t, _j, _f) in enumerate(meta) if s == x]
        for x in verts
    }
    target_basis = {
        x: [1 << i for i, (_s, t, _j, _f) in enumerate(meta) if t == x]
        for x in verts
    }
    pverts = tuple(x for x in verts if x in projectives)
    tverts = tuple(sorted(oracle["tau"][x] for x in injectives))

    def row_atom(u: int) -> LB:
        return span(
            mul(a, b)
            for x in pverts
            for a in source_basis[x]
            if meta[a.bit_length() - 1][1] == u
            for b in source_basis[u]
        )

    def col_atom(u: int) -> LB:
        return span(
            mul(a, b)
            for a in target_basis[u]
            for tv in tverts
            for b in target_basis[tv]
            if meta[b.bit_length() - 1][0] == u
        )

    row_atoms = {u: row_atom(u) for u in verts}
    col_atoms = {u: col_atom(u) for u in verts}

    def sums(atoms: dict[int, LB]) -> dict[tuple[int, ...], int]:
        out: dict[tuple[int, ...], int] = {}
        for mask in range(1 << len(verts)):
            b = LB()
            for j, u in enumerate(verts):
                if (mask >> j) & 1:
                    for z in atoms[u].basis():
                        b.add(z)
            out.setdefault(tuple(sorted(b.basis())), mask)
        return out

    rows = sums(row_atoms)
    cols = sums(col_atoms)
    assert len(rows) == len(cols) == 104

    def endpoint(v: int, x: int) -> int:
        ans = 0
        for i, (_s, t, _j, _f) in enumerate(meta):
            if t == x and ((v >> i) & 1):
                ans |= 1 << i
        return ans

    # A left module is represented inside a direct sum of left regular
    # projectives. ambient[j]=(copy,basis_index); all products stay in-copy.
    def left_action(
        a: int,
        v: int,
        ambient: list[tuple[int, int]],
        lookup: dict[tuple[int, int], int],
    ) -> int:
        ans = 0
        while v:
            bit = v & -v
            j = bit.bit_length() - 1
            copy, bi = ambient[j]
            av = mul(a, 1 << bi)
            while av:
                bb = av & -av
                bj = bb.bit_length() - 1
                ans ^= 1 << lookup[(copy, bj)]
                av ^= bb
            v ^= bit
        return ans

    def left_vertex_part(
        v: int, x: int, ambient: list[tuple[int, int]]
    ) -> int:
        ans = 0
        while v:
            bit = v & -v
            j = bit.bit_length() - 1
            _copy, bi = ambient[j]
            if meta[bi][0] == x:
                ans ^= bit
            v ^= bit
        return ans

    def ext1_signature(
        module_basis: list[int], ambient: list[tuple[int, int]]
    ) -> tuple[tuple[int, ...], tuple[int, ...], int, int]:
        """Return Ext^1(M,S_i), top(M), dim M, dim Omega(M)."""
        lookup = {entry: j for j, entry in enumerate(ambient)}
        module = span(module_basis)
        rad_module = span(
            left_action(r, m, ambient, lookup)
            for r in radical
            for m in module.basis()
        )
        topgens: list[tuple[int, int]] = []
        top_vector = []
        for x in verts:
            mx = span(left_vertex_part(m, x, ambient) for m in module.basis())
            rx = span(left_vertex_part(m, x, ambient) for m in rad_module.basis())
            gens = quotient_generators(mx.basis(), rx.basis())
            top_vector.append(len(gens))
            topgens.extend((x, g) for g in gens)

        # Minimal left-projective cover sum B e_x -> M, a |-> a*g.
        p0_meta: list[tuple[int, int, int]] = []
        columns: list[int] = []
        for c, (x, g) in enumerate(topgens):
            for a in target_basis[x]:
                bi = a.bit_length() - 1
                p0_meta.append((c, bi, meta[bi][0]))
                columns.append(left_action(a, g, ambient, lookup))
        assert span(columns).dim() == module.dim()

        kernel = []
        for y in verts:
            inds = [j for j, (_c, _bi, s) in enumerate(p0_meta) if s == y]
            local_kernel = kernel_columns([columns[j] for j in inds])
            for rel in local_kernel:
                glob = 0
                for q, j in enumerate(inds):
                    if (rel >> q) & 1:
                        glob |= 1 << j
                kernel.append(glob)
        kernel_space = span(kernel)
        assert kernel_space.dim() == len(p0_meta) - module.dim()

        p0_lookup = {(c, bi): j for j, (c, bi, _s) in enumerate(p0_meta)}

        def p0_action(a: int, v: int) -> int:
            ans = 0
            while v:
                bit = v & -v
                j = bit.bit_length() - 1
                c, bi, _s = p0_meta[j]
                av = mul(a, 1 << bi)
                while av:
                    bb = av & -av
                    bj = bb.bit_length() - 1
                    ans ^= 1 << p0_lookup[(c, bj)]
                    av ^= bb
                v ^= bit
            return ans

        radical_p0 = span(
            p0_action(r, 1 << j)
            for r in radical
            for j in range(len(p0_meta))
        )
        # This is the check that makes top(Omega M) equal Ext^1(M,S): the
        # chosen cover is minimal, so restriction Hom(P0,S)->Hom(Omega,S)
        # vanishes for every simple S.
        for k in kernel_space.basis():
            assert radical_p0.reduce(k)[0] == 0

        rad_kernel = span(
            p0_action(r, k) for r in radical for k in kernel_space.basis()
        )
        ext = []
        for y in verts:
            ky = span(
                k
                for k in kernel_space.basis()
                if all(
                    ((k >> j) & 1) == 0 or p0_meta[j][2] == y
                    for j in range(len(p0_meta))
                )
            )
            ry = span(
                k
                for k in rad_kernel.basis()
                if all(
                    ((k >> j) & 1) == 0 or p0_meta[j][2] == y
                    for j in range(len(p0_meta))
                )
            )
            ext.append(len(quotient_generators(ky.basis(), ry.basis())))
        return tuple(ext), tuple(top_vector), module.dim(), kernel_space.dim()

    def eta_module(
        right_module_basis: list[int],
    ) -> tuple[list[int], list[tuple[int, int]], dict[str, object]]:
        """Construct im Hom(f,B) in Hom(P1,B) for a minimal presentation."""
        module = span(right_module_basis)
        module_rad = span(
            mul(m, r) for m in module.basis() for r in radical
        )
        topgens: list[tuple[int, int]] = []
        for x in verts:
            mx = span(endpoint(m, x) for m in module.basis())
            rx = span(endpoint(m, x) for m in module_rad.basis())
            topgens.extend(
                (x, g)
                for g in quotient_generators(mx.basis(), rx.basis())
            )

        p0_meta: list[tuple[int, int, int]] = []
        columns = []
        for c, (x, g) in enumerate(topgens):
            for b in source_basis[x]:
                bi = b.bit_length() - 1
                p0_meta.append((c, bi, meta[bi][1]))
                columns.append(mul(g, b))
        kernel = []
        for y in verts:
            inds = [j for j, (_c, _bi, t) in enumerate(p0_meta) if t == y]
            for rel in kernel_columns([columns[j] for j in inds]):
                glob = 0
                for q, j in enumerate(inds):
                    if (rel >> q) & 1:
                        glob |= 1 << j
                kernel.append(glob)
        kernel_space = span(kernel)
        assert kernel_space.dim() == len(p0_meta) - module.dim()

        p0_lookup = {(c, bi): j for j, (c, bi, _t) in enumerate(p0_meta)}

        def p0_right_action(v: int, r: int) -> int:
            ans = 0
            while v:
                bit = v & -v
                j = bit.bit_length() - 1
                c, bi, _t = p0_meta[j]
                br = mul(1 << bi, r)
                while br:
                    bb = br & -br
                    bj = bb.bit_length() - 1
                    ans ^= 1 << p0_lookup[(c, bj)]
                    br ^= bb
                v ^= bit
            return ans

        kernel_rad = span(
            p0_right_action(k, r)
            for k in kernel_space.basis()
            for r in radical
        )
        p1gens: list[tuple[int, int]] = []
        for y in verts:
            ky = span(
                k
                for k in kernel_space.basis()
                if all(
                    ((k >> j) & 1) == 0 or p0_meta[j][2] == y
                    for j in range(len(p0_meta))
                )
            )
            ry = span(
                k
                for k in kernel_rad.basis()
                if all(
                    ((k >> j) & 1) == 0 or p0_meta[j][2] == y
                    for j in range(len(p0_meta))
                )
            )
            p1gens.extend(
                (y, g)
                for g in quotient_generators(ky.basis(), ry.basis())
            )
        assert span(
            p0_right_action(g, b)
            for y, g in p1gens
            for b in source_basis[y]
        ).dim() == kernel_space.dim()

        # Hom(P1,B)=sum B e_y; coordinates retain the P1-copy label.
        ambient: list[tuple[int, int]] = []
        ambient_lookup: dict[tuple[int, int], int] = {}
        for d, (y, _g) in enumerate(p1gens):
            for a in target_basis[y]:
                bi = a.bit_length() - 1
                ambient_lookup[(d, bi)] = len(ambient)
                ambient.append((d, bi))
        images = []
        for c, (x, _g) in enumerate(topgens):
            for a in target_basis[x]:
                out = 0
                for d, (_y, kgen) in enumerate(p1gens):
                    val = 0
                    kk = kgen
                    while kk:
                        bit = kk & -kk
                        j = bit.bit_length() - 1
                        c2, bi, _t = p0_meta[j]
                        if c2 == c:
                            val ^= mul(a, 1 << bi)
                        kk ^= bit
                    while val:
                        bit = val & -val
                        bi = bit.bit_length() - 1
                        out ^= 1 << ambient_lookup[(d, bi)]
                        val ^= bit
                images.append(out)
        eta = span(images)
        lookup = {entry: j for j, entry in enumerate(ambient)}
        for r in [1 << i for i in range(algebra_dim)]:
            for m in eta.basis():
                assert eta.reduce(left_action(r, m, ambient, lookup))[0] == 0
        details = {
            "right_module_dim": module.dim(),
            "right_p0_summands": len(topgens),
            "right_syzygy_dim": kernel_space.dim(),
            "right_p1_summands": len(p1gens),
            "eta_dim": eta.dim(),
        }
        return eta.basis(), ambient, details

    row_key = next(key for key, mask in rows.items() if mask == 224)
    eta_basis, eta_ambient, eta_details = eta_module(list(row_key))
    eta_ext, eta_top, eta_dim, eta_omega_dim = ext1_signature(
        eta_basis, eta_ambient
    )

    regular_ambient = [(0, i) for i in range(algebra_dim)]
    # Control calculation: every indecomposable left projective B e_x has
    # zero Ext^1 signature, and the expected one-dimensional top.
    for x in verts:
        proj_basis = [a for a in target_basis[x]]
        ext, top, dim, omega_dim = ext1_signature(proj_basis, regular_ambient)
        expected_top = tuple(int(y == x) for y in verts)
        assert ext == tuple(0 for _ in verts)
        assert top == expected_top
        assert dim == len(target_basis[x])
        assert omega_dim == 0

    signatures: dict[tuple[int, ...], list[tuple[int, tuple[int, ...], int, int]]] = {}
    for key, mask in cols.items():
        column_space = span(key)
        for a in [1 << i for i in range(algebra_dim)]:
            for m in column_space.basis():
                assert column_space.reduce(mul(a, m))[0] == 0
        ext, top, dim, omega_dim = ext1_signature(list(key), regular_ambient)
        signatures.setdefault(ext, []).append((mask, top, dim, omega_dim))

    matching = signatures.get(eta_ext, [])
    print("field GF(2)")
    print("boundary vertices", tuple(x + 1 for x in verts))
    print("dim B", algebra_dim, "row states", len(rows), "column states", len(cols))
    print("p", tuple(x + 1 for x in pverts), "t", tuple(x + 1 for x in tverts))
    print("row mask 224 support", tuple(verts[j] + 1 for j in range(len(verts)) if (224 >> j) & 1))
    print("eta construction", eta_details)
    print("eta dim", eta_dim, "eta top", eta_top, "eta Omega dim", eta_omega_dim)
    print("eta Ext1(-, simples)", eta_ext)
    print("number of distinct column Ext1 signatures", len(signatures))
    print("column Ext1 signatures", tuple(sorted(signatures)))
    print("columns with matching Ext1 signature", len(matching))
    for item in matching:
        print("MATCH", item)
    assert not matching, "Ext^1 did not separate eta(M_224) from all columns"

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    command = (
        "bash tools/uv-run python "
        "experiments/op-invariance/ringel_eta_trace_stable_obstruction.py"
    )
    payload = {
        "date": now,
        "field": "GF(2)",
        "module_convention": (
            "right trace modules over the costable Auslander boundary B; "
            "Ringel eta outputs left B-modules"
        ),
        "scope": (
            "hereditary D4, all 104 column trace modules, one certified "
            "row-trace witness U={10,11,12}"
        ),
        "command": command,
        "boundary_vertices_one_based": [x + 1 for x in verts],
        "dim_B": algebra_dim,
        "row_state_count": len(rows),
        "column_state_count": len(cols),
        "p_vertices_one_based": [x + 1 for x in pverts],
        "t_vertices_one_based": [x + 1 for x in tverts],
        "witness": {
            "row_mask": 224,
            "row_support_one_based": [
                verts[j] + 1 for j in range(len(verts)) if (224 >> j) & 1
            ],
            "eta_construction": eta_details,
            "eta_dimension": eta_dim,
            "eta_top_vector": list(eta_top),
            "eta_syzygy_dimension": eta_omega_dim,
            "eta_ext1_simple_signature": list(eta_ext),
        },
        "column_ext1": {
            "distinct_signature_count": len(signatures),
            "signatures": [list(sig) for sig in sorted(signatures)],
            "matching_column_count": len(matching),
        },
        "asserted_controls": [
            "B multiplication has a two-sided identity",
            "there are exactly 104 distinct row and 104 distinct column states",
            "eta and every column space are left B-submodules",
            "every projective cover used is surjective and minimal",
            "every indecomposable left projective has zero Ext1-simple signature",
        ],
    }
    args.json.parent.mkdir(parents=True, exist_ok=True)
    args.markdown.parent.mkdir(parents=True, exist_ok=True)
    args.json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    signatures_text = ", ".join(str(tuple(sig)) for sig in sorted(signatures))
    args.markdown.write_text(
        f"""# Ringel eta does not carry the D4 trace family to its column family, even stably

Date: `{now}`

Command: `{command}`

Conventions: the hereditary D4 algebra and all Hom spaces are computed over
`GF(2)`.  The costable Auslander boundary is
`B = Gamma/Gamma i Gamma`, with right row-trace modules and left column-trace
modules.  Boundary vertices are `{tuple(x + 1 for x in verts)}`.

## Certified witness

Both trace semilattices have `104` states.  For row mask `224`, namely
`U = {tuple(verts[j] + 1 for j in range(len(verts)) if (224 >> j) & 1)}`,
the exact minimal-presentation construction gives

```text
dim eta(M_U) = {eta_dim}
top eta(M_U) = {eta_top}
dim Omega eta(M_U) = {eta_omega_dim}
Ext1_B(eta(M_U), simples) = {eta_ext}
```

The 104 column modules have only `{len(signatures)}` distinct
`Ext1(-, simples)` signatures:

```text
{signatures_text}
```

None equals `{eta_ext}`.

## Interpretation

Adding or deleting projective summands does not change
`Ext1_B(-, S_i)`.  Therefore `eta(M_U)` is not stably isomorphic to any
column module, and no arbitrary projective bookkeeping repairs this witness.
This refutes the proposed objectwise use of Ringel's stable duality to match
the universal-image row modules with the column modules.  It does **not**
refute the equality of their cardinalities or an aggregate counting mechanism
that is not induced objectwise by `eta`.
""",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
