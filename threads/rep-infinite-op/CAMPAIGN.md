# Campaign: representation-infinite OP at corank two

Date: 2026-07-29T23:35:49+09:00
Agent: Codex
Status: resolved

## Exact target

Let `A` be a basic finite-dimensional representation-infinite algebra over an
algebraically closed field, and let `ind A` be a fixed set of indecomposable
finite-dimensional right modules.  For `i >= 0`, define

```text
qbar_i(A) = #{D subset ind A : |D|=i and add(ind A \ D) is quotient-closed},
sbar_i(A) = #{D subset ind A : |D|=i and add(ind A \ D) is submodule-closed}.
```

Resolve

```text
qbar_2(A) = sbar_2(A)
```

for every such `A`, either by proof or by a certified counterexample.

## Scope and exclusions

The campaign may use actual module-category trace and reject, almost-split
sequences, infinite Auslander--Reiten components, suitable locally finite
combinatorics, literature, and closed computational searches over convenient
exact fields.  A proof for all finite-dimensional algebras under a stated
weaker field hypothesis is also a resolution.

The target concerns cofinite subcategories of `mod A`; no rank polynomial of
the infinite set `ind A` is assumed.  Abstract infinite translation quivers
are admissible test objects but do not settle the algebraic target unless
realizability is proved.  Existing owner-parked covering and Coxeter routes
from `op-invariance` are not resumed.  Repository-wide exclusions and the
QPA backend policy remain in force.

## Resolution standard

Resolution requires either:

1. a complete proof of the displayed equality at the stated scope, including
   finiteness of both counts and an audit of every infinite-AR step; or
2. a canonical counterexample: a concise mathematical refutation, a
   machine-checkable certificate, and a re-verification script.

A representation-finite proof, an abstract nonrealizable translation-quiver
witness, a bounded census, or an equivalent boundary-count reformulation is
progress rather than resolution.

## Return conditions

Continue while a credible proof or counterexample route has worthwhile
expected value.  Return for owner direction only after exact resolution, when
new authority is necessary, or when all live routes meet a precise durable
obstruction and further work has clearly diminishing expected value.

## Resolution

Resolved by certified counterexample on 2026-07-29.  For

```text
A = k(1 -a-> 2 -b,c-> 3)/(ac)
```

over any field, `A` has the Kronecker algebra as a quotient and is therefore
representation-infinite, while

```text
qbar_2(A)=5,   sbar_2(A)=6.
```

See `notes/2026-07-29-234732-corank-two-counterexample.md`.
