# A negative trivial-Kronecker host and its Auslander-completion obstruction

Date: 2026-08-10T00:49:51+0900

Agent: Codex

## Construction

Let `H` be the two-arrow Kronecker path algebra over `GF(2)` and `T=T(H)`.
Use right modules and the doubled-quiver presentation recorded in
[`trivial-kronecker-auslander-completion-gf2.md`](../../../results/cartan-determinant-counterexample/trivial-kronecker-auslander-completion-gf2.md).
Let `P1` be the inflated `H`-projective with dimension vector `(1,2)`, and
let `X` be the inflated `(1,1)` regular brick with one identity arrow. For

```text
M_minus = T direct_sum P1 direct_sum X
```

with `T` basicized into its two projective summands, exact QPA Hom spaces give

```text
C(End_T(M_minus)) =
[[2,2,1,1],
 [2,2,2,1],
 [1,2,1,1],
 [1,1,0,1]],
```

whose determinant is `-1`. This is a concrete negative-orientation
endomorphism algebra at rank four, not a Cartan counterexample: the second
simple satisfies the exact module recurrence

```text
Omega^9(S) isomorphic_to (Omega^5(S))^4,
dimvec Omega^5(S)=(6,4,8,4).
```

Consequently its projective dimension is infinite.

## Canonical completion test

Coelho--Platzeck's representation-dimension theorem for trivial extensions
of hereditary algebras suggests adjoining the hereditary projectives and
injectives and their first/second-type companions. After basicization, the
fixed one-step completion pool used here has eight modules:

```text
P2, I1, I2, coOmega(P1), coOmega(P2),
Omega(I1), Omega(I2), Omega(X).
```

All 256 subsets containing `M_minus` were checked. Only three have determinant
`-1`: the core, the core plus `I1`, and the core plus `coOmega(P2)`. The last
two also have exact four-step fourfold syzygy recurrences, with nonzero
`Omega^5` dimension vectors `(8,4,8,4,0)` and `(8,12,0,4,16)` respectively.
Thus all three have infinite global dimension.

The Coelho--Platzeck-shaped full completion has determinant `1` and global
dimension `3`; adjoining the pathological brick `X` leaves determinant `1`
and global dimension `3`. The finite-resolution compiler therefore repairs
the sign in this exact scope.

This does not prove a general determinant theorem for gendo-symmetric
algebras, nor does it exclude completions using modules outside the fixed
pool. It does show that the most canonical symmetric-pathology compiler has
the same failure mode as Auslander--Reiten knitting: negative orientation is
available before resolution, but the standard finite-global-dimension
completion removes it.

## Evidence

- Program:
  [`trivial-kronecker-auslander-completion-qpa.py`](../../../experiments/cartan-determinant-counterexample/trivial-kronecker-auslander-completion-qpa.py)
- Human-readable computation record:
  [`trivial-kronecker-auslander-completion-gf2.md`](../../../results/cartan-determinant-counterexample/trivial-kronecker-auslander-completion-gf2.md)
- Local machine-readable output:
  `data/cartan-determinant-counterexample/trivial-kronecker-auslander-completion-gf2.json`
- Literature motivation: F. U. Coelho and M. I. Platzeck, *On the
  representation dimension of some classes of algebras*, J. Algebra 275
  (2004), 615--628, DOI `10.1016/j.jalgebra.2003.09.022`, Theorem 3.3.

## Canonical implications

The theory-first campaign now has a sharp negative host and a sharp compiler
obstruction. A successful endomorphism-algebra construction should not use
the unmodified Coelho--Platzeck completion or only first syzygy/cosyzygy
summands from this pool. The next plausible repair must be a nonstandard
finite-global-dimension resolution whose determinant effect can be controlled
before computation.
