# Hammock- and von-Höhne-free zero-end boundary replacement

Date: 2026-08-23T13:56:59+09:00
Agent: Codex (GPT-5.6)

## Status

Proved/agent.

The two places in the magnitude proof previously supported by von Höhne's
coordinate theorem need only the following strictly weaker statement.

## Zero-end boundary lemma

Let `A` be a basic representation-finite, representation-directed algebra
over an algebraically closed field.  If

```text
0 -> X -> Y -> Z -> 0
```

is an almost-split sequence and `S` is simple, then

```text
[X:S]=0  implies  [Z:S]<=1,
[Z:S]=0  implies  [X:S]<=1.                         (1)
```

This proof uses neither von Höhne nor finite-hammock theory.

### Support reduction

Replace `A` by the idempotent factor supported on `Y`.  Its module category is
the full exact subcategory of modules on that support.  Both almost-split
factorization properties restrict to this subcategory and minimality is
unchanged, so the displayed sequence remains almost split.  Exactness gives

```text
supp Y = supp X union supp Z.
```

Writing `Y=direct_sum_i Y_i`, one of `X`, `Z`, or a summand `Y_i` contains the
supports of all terms.  If all components `X->Y_i` are epic, use `X`; if all
components `Y_i->Z` are monic, use `Z`.  In the remaining case choose a monic
component `X->Y_1` and an epic component `Y_j->Z`.  The almost-split relation
forces `j=1`, and the other middle summands map monomorphically to `Z`; hence
`Y_1` contains all supports.  This is Ringel, *Tame algebras and integral
quadratic forms*, 6.4(1), printed p. 357, with the proof just recalled.

The support factor therefore has a sincere indecomposable directing module.
Ringel 2.4(7)--(9), printed pp. 76--78, gives

```text
gl.dim A<=2,
the Euler quadratic form chi_A is weakly positive,
dim X and dim Z are positive roots of chi_A.          (2)
```

Also `pd Z<=1`.  Otherwise Ringel 2.4(1) gives a nonzero map from an
indecomposable injective `I` to `tau Z=X`.  Sincerity supplies a nonzero map
`Y_i->I`, producing a forbidden cycle `I->X->Y_i->I`.  Likewise
`Hom_A(Z,A)=0`: a nonzero `Z->P` to an indecomposable projective, a map
`P->Y_i` supplied by sincerity, and the AR component `Y_i->Z` would form a
cycle.  Ringel 2.4(4), printed p. 75, now gives

```text
x=dim X=z Phi_A.                                      (3)
```

### Coordinate calculation and module-side guard

Use Ringel's left-module, row-vector convention.  If `C` is the Cartan matrix,
then

```text
Phi=-C^(-T)C,                 p(i)=e_i C^T,
<u,v>=u C^(-T) v^T.
```

For a positive root `u`, weak positivity and
`chi(u)=chi(p(i))=1` give

```text
u_i-(u Phi)_i
 =chi(u+p(i))-chi(u)-chi(p(i))
 >=-1.                                                (4)
```

Thus `(u Phi)_i<=u_i+1`.  Passing to `A^op`, whose Coxeter matrix is
`Phi^(-1)` and whose quadratic form has the same roots, gives
`(u Phi^(-1))_i<=u_i+1`.  From (3), if `z_i=0` then `x_i<=1`; if `x_i=0`
then `z_i<=1`.  This is exactly (1).  For the paper's right-module convention,
the calculation is applied to the opposite algebra; the numerical conclusion
is unchanged.

## The classical projective and injective boundary

A representation-directed algebra is triangular.  A representation-finite
triangular basic algebra over an algebraically closed field is schurian:

```text
dim_k e_i A e_j<=1.                                   (5)
```

Martínez-Villa--de la Peña, *The universal cover of a quiver with relations*,
J. Pure Appl. Algebra 30 (1983), Lemma 2.2, printed p. 280, proves the locally
representation-finite version.  Immediately before the lemma they quote
Jans's result that the Hom bimodule between two indecomposable projectives is
uniserial over one endpoint endomorphism ring.  Here the endpoint rings are
`k`, so the Hom space has dimension at most one.  The underlying source is
J. P. Jans, *On the Indecomposable Representations of Algebras*, Ann. of Math.
(2) 66 (1957), 418--429.  This is a classical representation-finiteness input,
not a hammock result.

Consequently every simple composition multiplicity in an indecomposable
projective or injective is at most one.

## Application to the primitive factor

Let `E` be simple with primitive idempotent `e`, put `B=A/AeA`, and let

```text
Q=(A-mod)/[B-mod],             d_R=[R:E].
```

Iyama II, 1.4(2), describes the AR species of `Q` by restriction from that of
`A-mod`.  In particular, an indecomposable tau-projective `R` of `Q` is either
ambient projective, or is nonprojective with `tau_A R` in `B-mod`.  For
completeness, if both `R` and `tau_A R` survive, composition-factor additivity
forces an ambient middle summand to survive as well; hence the restricted tau
sequence is nonzero and `R` is not tau-projective in `Q`.  The opposite
argument gives the tau-injective dichotomy.

In the ambient-projective case, (5) gives `d_R<=1`.  In the other case, apply
(1) to the almost-split sequence ending at `R`, since `d_(tau_A R)=0`.  Every
surviving object has positive `E`-multiplicity, so `d_R=1`.  Dually every
indecomposable tau-injective of `Q` also has value one.  Thus the boundary
input used by the Iyama--incidence realization is now independent of von
Höhne and finite-hammock theory.

## Crossing-arrow cancellation

Suppose an irreducible occurrence `M->Y` crosses from `B-mod` to its
complement.  The module `M` is not injective: otherwise the irreducible map is
epic, and its quotient `Y` would still be a `B`-module.  Hence
`Z=tau_A^(-1)M` exists.  Additivity on the almost-split sequence starting at
`M` gives

```text
d_Z=sum_U a(M,U)d_U>0.
```

Since `d_M=0`, (1) makes the sum at most one.  It is therefore exactly one,
so there is exactly one crossing-arrow occurrence in that middle term, with
multiplicity.

Conversely, every nonambient tau-projective `Z` has `M=tau_A Z` in `B-mod`;
the same equality produces exactly one crossing occurrence from `M`.  Thus
crossing occurrences of this orientation are in bijection with the
nonambient tau-projective boundary.  Dually, the target of an arrow crossing
into `B-mod` is not projective, and almost-split sequences ending there give a
bijection with the nonambient tau-injective boundary.  These are the two
bijections required by the block mesh-matrix cancellation.

## Role of the equidistribution paper

Enomoto's *An equidistribution conjecture for quotient-closed and
submodule-closed subcategories*, arXiv:2608.18024v2, identifies the same row
with a mixed Coxeter coordinate:

```text
mu_D(a,x)
 =dim_k ((mod A)/[C_D])(X_a,X_x).
```

At `X_a=P(E)` and `C_D=B-mod`, this is exactly `d_X=[X:E]`.  Its mesh
recurrence is therefore useful for formalization and conceptual organization.
It cannot prove the boundary value one from abstract Coxeter data alone.  The
verified witness in
[`../../../results/magnitude-module-categories/coxeter-thin-boundary-obstruction.md`](../../../results/magnitude-module-categories/coxeter-thin-boundary-obstruction.md)
has a unique reduced selected subword and a nonnegative mixed row supported
exactly on that subword, but the row has value two at a position which is both
relative projective and relative injective.  The witness is not asserted to be
realizable by a module category; it isolates the missing realizability input
provided above.

## Exact dependency cone

The replacement uses:

- Iyama, *tau-Categories II: Nakayama Pairs and Rejective Subcategories*,
  Algebr. Represent. Theory 8 (2005), 449--477, especially 1.4(2);
- Ringel, *Tame Algebras and Integral Quadratic Forms*, LNM 1099 (1984),
  2.4(1),(4),(7)--(9) and 6.4(1);
- Martínez-Villa--de la Peña, Lemma 2.2, with the classical Jans
  uniseriality input; and
- the displayed weak-positivity calculation.

It uses no theorem of von Höhne, Ringel--Vossieck, finite-hammock
realization, hammock length inequality, no-strong-hook theorem, or hammock
side decomposition.

There is one further source guard for the complete short proof.  Its
standardness input should be read directly from Ringel 2.4(10)--(11), printed
pp. 79--80: a connected representation-finite algebra has one finite AR
component, directedness makes this finite translation component
preprojective, and a preprojective component is standard.  Thus the earlier
short note's convenient pointer through Ringel--Vossieck is not part of the
current dependency cone.

Local check surfaces:

- `references/derived/text/iyama-tau-categories-II.txt`, published
  pp. 454--455 for 1.4(2);
- `references/derived/text/ringel-tame-algebras-2-4-modules.ocr.txt` and
  `references/derived/text/ringel-tame-algebras-6-4.ocr.txt`;
- `references/derived/text/martinezvilla-pena-universal-cover.txt`, lines
  195--218 and printed p. 280, checked against the rendered page image; and
- `references/derived/text/jans-on-the-indecomposable-representations-of-algebras.txt`.

## Canonical implications

- Claim 3's unit tau-boundary and the crossing cancellation in the short
  directed proof no longer depend on von Höhne or finite-hammock theory.
- The current proof of Claim 21 has no load-bearing Ringel--Vossieck or
  von Höhne citation.
- The equidistribution/Coxeter recurrence remains a useful interface, but
  abstract Coxeter combinatorics alone is not a valid replacement proof.
