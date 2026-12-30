Date: 2026-07-11 18:25 JST
Agent: codex
Type: correction

# Finite-field correction: the two-sided socle is multiplicity-free over every split field

## Outcome

Lemma 2.2 of `2026-07-11-1753-ideal-minimal-faithful-cage.md` proves that, for
a connected nonsemisimple split basic representation-finite algebra over an
**infinite** field,

```text
dim_k e_i Sigma(A)e_j <= 1,
Sigma(A)={a in A: (rad A)a=a(rad A)=0}.               (0.1)
```

The infinite-field restriction is unnecessary.  Over a finite field, replace
the projective line of one-copy quotients by graph submodules in arbitrarily
large powers of the same indecomposable projective.  Irreducible companion
matrices make the resulting quotients indecomposable.

### Theorem

Let `k` be any field and let `A` be a connected, nonsemisimple, split basic
finite-dimensional `k`-algebra.  If `A` is representation-finite, then (0.1)
holds for every pair `(i,j)`.

Consequently, in the dimension-minimal OP counterexample reduction over an
arbitrary split field, the nonzero components `e_i Sigma(A)e_j` are precisely
the finitely many one-dimensional minimal two-sided ideals.  The bridge hit
criterion and finite minimal-ideal inclusion-exclusion from the earlier note
therefore retain their literal one-dimensional form over finite fields as well.

The split hypothesis remains load-bearing.  This note makes no claim that a
nonsplit simple `D_i`--`D_j` socle bimodule is one-dimensional over `k`.

## 1. Infinite fields

For completeness, suppose

```text
W=e_i Sigma(A)e_j,        dim_k W >= 2.               (1.1)
```

Every line `L subset W` is a right submodule and a two-sided ideal, because
the radical kills `W` on both sides and the split semisimple residues act by
scalars.  Put `P=e_iA`.  The modules `P/L` have simple top and hence are
indecomposable.  An isomorphism `P/L -> P/L'` lifts to an automorphism of the
projective cover `P`; modulo the radical this automorphism is scalar, and its
radical part kills `W`.  It therefore fixes every line of `W`, forcing
`L=L'`.  If `k` is infinite, the infinitely many lines give infinitely many
pairwise nonisomorphic indecomposables.  This is the earlier proof.

## 2. Finite fields: graph submodules

Now let `k=GF(q)`.  Choose linearly independent `w_1,w_2 in W`.  For every
`n>=1`, choose a monic irreducible polynomial `f_n in k[x]` of degree `n`,
and let `T_n in M_n(k)` be its companion matrix.  Such a polynomial exists
for every `n` over a finite field.

Inside

```text
W^n = k^n tensor_k W subset P^n
```

define the `n`-dimensional graph subspace

```text
L_n={v tensor w_1 + T_n v tensor w_2 : v in k^n}.     (2.1)
```

Because `WJ=0` and the right action of `A/J=k^r` on `W=e_iWe_j` is scalar
through the `j`-coordinate, every `k`-subspace of `W^n` is a right
`A`-submodule.  Thus

```text
Q_n=P^n/L_n                                               (2.2)
```

is an `A`-module.  Since `W subset rad P`, the map `P^n -> Q_n` is a
projective cover and `top Q_n=S_i^n`.

## 3. Endomorphism-ring calculation

Write

```text
E_n={g in End_A(P^n):g(L_n) subset L_n}.              (3.1)
```

Lifting along the projective cover and then descending gives a surjection

```text
E_n -> End_A(Q_n),                                    (3.2)
```

whose kernel consists of the maps `P^n -> P^n` with image in `L_n`.

There is a residue map

```text
End_A(P^n)=M_n(e_iAe_i) -> M_n(k).                    (3.3)
```

The radical kernel in (3.3) acts as zero on `W^n`, because
`(rad A)W=0`.  Hence a residue matrix `G` preserves (2.1) exactly when

```text
G T_n=T_n G.                                          (3.4)
```

Conversely, every `G` satisfying (3.4) lifts entrywise through
`k e_i subset e_iAe_i` to an element of `E_n`.  Therefore (3.3) restricts
to a surjection

```text
E_n -> C_(M_n(k))(T_n).                               (3.5)
```

The kernel is the nilpotent ideal `M_n(e_i(rad A)e_i)`.  The kernel of
(3.2) lies inside this radical kernel: a map with image in
`L_n subset rad(P^n)` induces zero on the top of `P^n`.  Thus (3.5) descends
to

```text
End_A(Q_n) -> C_(M_n(k))(T_n)                         (3.6)
```

with nilpotent kernel.

Since `T_n` is the companion matrix of an irreducible polynomial,

```text
C_(M_n(k))(T_n)=k[T_n] isomorphic to GF(q^n),          (3.7)
```

a field.  A finite-dimensional algebra with nilpotent kernel and division
quotient is local.  Hence `End_A(Q_n)` is local, so `Q_n` is indecomposable.

Finally, `top Q_n=S_i^n`; the modules `Q_n` for different `n` are therefore
pairwise nonisomorphic.  This contradicts representation-finiteness and proves
(0.1) over finite fields.

## 4. Audit and campaign consequence

The construction uses quotients of **direct sums** `P^n`, so it does not
repeat the single-copy trap from the OP checklist.  The lift kernel in (3.2)
is contained in the radical kernel because `L_n` lies in `rad(P^n)`; this is
the load-bearing step ensuring that no extra semisimple endomorphisms survive.
Extra dimensions of `W` beyond the chosen span of `w_1,w_2` do not change
(3.4): membership in the graph (2.1) is tested in that fixed two-dimensional
coordinate plane.

Thus the ideal-minimal faithful cage is uniform over all split fields:

```text
minimal OP counterexample over split k
  => multiplicity-free two-sided socle
  => finitely many one-dimensional bridges
  => exact Boolean minimal-ideal inclusion-exclusion.   (4.1)
```

What remains field-sensitive is nonsplit residue structure, not the finiteness
of the ground field itself.

## Proposed ledger changes

1. Correct the scope of the multiplicity-free two-sided-socle lemma from
   infinite/algebraically closed split fields to **every split field**.
2. Cite the graph-submodule construction (2.1)--(3.7) as the finite-field
   proof: irreducible companion matrices give indecomposable quotients
   `P_i^n/L_n` of unbounded top multiplicity.
3. Retain the nonsplit caveat: simple division-bimodule socle components need
   not be one-dimensional over `k` and require the separate descent/species
   analysis.

## Independent audit addendum

The finite-field construction was independently audited during the campaign.
Two implicit points are worth making explicit.

First, `W subset J`: every line in `W` is a minimal two-sided ideal, and the
connected nonsemisimple argument of Lemma 2.1 in the earlier note puts every
such ideal in `J`.  Thus `L_n subset rad(P^n)` really is automatic here.

Second, one may shorten the locality step.  With
`E=End_A(P)` and `N=M_n(rad E)`, the stabilizer algebra in (3.1) satisfies

```text
N subset E_n,       E_n/N isomorphic to k[T_n].       (A.1)
```

Hence `E_n` itself is local, and `End_A(Q_n)`, being a unital quotient of
`E_n`, is local.  The more precise kernel calculation in (3.6) is consistent
with this: maps into `L_n` have zero top map and lie in `N`.  Depending on row
versus column matrix conventions, (3.4) may read
`G T_n^t=T_n^t G`; its centralizer is the same field.  No correction to the
theorem is needed.
