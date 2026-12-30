# Finite-field specialization preserves the counterexample data

Date: 2026-07-26T11:19:30+09:00
Agent: codex, with an independent proof audit by internal agent
`specialization_audit` and a second audit by `theorem_package_audit`
Status: proved/agent

## Theorem

Let `A` be a finite-dimensional split-basic algebra over an arbitrary field
`k`, with `n` simple modules and

```text
gldim(A)=d<infinity.
```

There is a finite field `F` and a split-basic finite-dimensional `F`-algebra
`A_F` such that

```text
dim_F A_F=dim_k A,
number of simples of A_F=n,
C(A_F)=C(A),
gldim(A_F)=d.
```

The minimal projective resolutions of the corresponding left and right
simple modules can be chosen with the same projective multiplicities in
every degree.  In particular, every split-basic Cartan-determinant
counterexample over any field specializes to a counterexample over a finite
field.

If `char(k)=p>0`, the finite field can be chosen in characteristic `p`.  If
`char(k)=0`, then for every sufficiently large prime `p`, a suitable finite
extension of `GF(p)` occurs as a specialization field.

## A finite-type model

Write `J=rad A` and choose primitive orthogonal idempotents
`e_1,...,e_n` with

```text
A/J isomorphic to k^n.
```

Choose a `k`-basis consisting of the `e_i` together with bases of every
Peirce component `e_iJe_j`.  Let `R_0` be the subring of `k` generated over
the prime ring by the finitely many multiplication structure constants in
this basis.

The free `R_0`-module on the chosen basis is an algebra `A_0`.  The span
`J_0` of the radical basis is a nilpotent ideal and

```text
A_0/J_0 isomorphic to R_0^n,
A_0 tensor_(R_0) k isomorphic to A.
```

For every field-valued fiber, the image of `J_0` is nilpotent and the
quotient is a product of copies of the field.  Thus it is exactly the
fiber's Jacobson radical, the idempotents remain primitive, and the fiber is
split basic with `n` simples.

The Peirce-adapted basis also gives

```text
rank_R(e_i A_0 e_j)=dim_k(e_iAe_j).
```

Since the repository Cartan entries are

```text
C(A)_(i,j)=dim_k(e_iAe_j),
```

every fiber has the same Cartan matrix and total dimension.

## Preserving the minimal resolutions

Choose the minimal projective resolution of every left and right simple of
`A`.  Express each projective term as a sum of the `Ae_j` and every
differential as a finite matrix with entries in `A`.  Enlarge `R_0` inside
`k` by the finitely many coefficients in those matrices and call the
resulting finite-type integral domain `R`.

Let `K=Frac(R)`.  The descended complexes become exact after tensoring with
`k`.  Since `k/K` is faithfully flat, they are exact over `K`.  Their
homology modules over `R` are finite torsion modules, so one localization
kills all of them.

Generic exactness alone is not sufficient: tensoring with a residue field
need not be flat.  Localize again so that every cycle module in every
complex is free over the coefficient ring.  Each exact complex then splits
into short exact sequences of coefficient modules with free quotient.
Consequently all of the complexes remain exact after arbitrary base change
from the final localized ring.

Every positive differential still has entries in the descended nilpotent
ideal.  Hence every specialized resolution is minimal.  Its projective
terms and multiplicities are unchanged.  All specialized simples therefore
have the same projective dimensions as the original simples, including a
simple attaining `d`.  This proves exact equality of global dimensions, not
merely an upper bound.

## Choosing a finite field

The final coefficient ring is a localization of a finite-type integral
domain over `GF(p)` in positive characteristic or over `Z` in
characteristic zero.  Every closed point has a finite residue field.

In characteristic `p`, this gives a finite extension of `GF(p)`.  In
characteristic zero, the morphism to `Spec Z` is dominant and of finite
type, so its image contains a nonempty open subset.  Every sufficiently
large prime has a nonempty fiber, and that fiber has a closed point over
some finite extension of `GF(p)`.

## Scope

This is an existence and specialization theorem.  It does not imply:

- that `GF(2)` suffices;
- an effective bound on the characteristic or extension degree;
- that an arbitrary reduction of a fixed integral model is good;
- that a finite-field example lifts to characteristic zero; or
- the corresponding statement for nonsplit algebras, whose simple division
  rings and Cartan matrix can change under scalar extension.

## Canonical implications

- The union of all finite fields is a complete discovery domain for
  split-basic Cartan-determinant counterexamples.
- Finite-field search is no longer only a heuristic reduction of the
  split-basic existence problem, although any one field retains only its
  literal field scope.
- A minimal split-basic counterexample may be sought over a finite field
  without changing its number of simples, dimension, Cartan matrix, global
  dimension, or minimal simple Betti tables.
