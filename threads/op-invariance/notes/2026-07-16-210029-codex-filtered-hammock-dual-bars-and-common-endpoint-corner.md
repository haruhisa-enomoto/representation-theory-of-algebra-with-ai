Date: 2026-07-16T21:00:29+09:00
Agent: codex
Type: theory
Campaign: representation-directed graded OP
Strand: filtered boundary transport
Related strands: augmented Schur bars, Iyama invertible pairs, hammock adjointness, Claim 110

# Filtered hammock-dual bars and the common two-endpoint corner

## Outcome

The augmented Schur bar has a canonical cross-shore dualization before any
minimalization.  For an ordinary algebra vertex `i`, let `P_i` and `I_i` be
the corresponding indecomposable projective and injective.  Pointwise duality
and Nakayama evaluation give

```text
D Hom(P_i,-) = Hom(-,I_i).
```

Apply this duality to the *entire* one-sided augmented bar
`B_E(P_i,-)`, and then use the normalized relative bar resolution over the
directed Auslander category.  The result is a finite functorial projective
complex.  It has four load-bearing properties.

1. Its degree-zero homology is exactly the backward annihilator functor from
   claim 91, and its higher homology is the dual of the augmented-bar
   surplus.
2. The selected-support filtration is strict and functorial.  Adding a
   selected object reverses the rank-one pivot exact sequence under duality;
   the shifted left/right pivot tensor becomes a subcomplex on the dual
   shore.  Thus the orientation reversal and the one-step parity/grade shift
   in claim 110 occur at chain level.
3. For endpoints `P_i,I_j`, dualizing from the left and from the right gives
   two finite projective models of the same scalar complex
   `D B_E(P_i,I_j)`.  A two-sided relative bar supplies a canonical filtered
   quasi-isomorphism zigzag between them.  Hence the boundary maps are actual
   composition/bar maps; no coefficient-one owner border or basis choice is
   inserted.
4. After minimalization, every special radical-layer window satisfying
   Iyama's `pd >= 2` condition is exactly an invertible-pair window.  The
   projective and injective wall simples are precisely where that theorem
   stops.  The required claim-110 comparison is therefore reduced to
   identifying its two logical RHS loci with the two wall subquotients of this
   common filtered complex.

This constructs the previously missing *raw filtered cross-shore complex*.
It does not yet prove that the Q/S gate indicator complexes are its asserted
wall subquotients, and therefore does not prove claim 110 or OP.

## 1. The finite functorial relative resolution

Let

```text
C=add(ind A)
```

for a representation-directed algebra over an algebraically closed field.
Fix a Hom-compatible order.  Then `End_C(X)=k` for every indecomposable and
the category radical `J` moves strictly forward in this order.  Let `Lambda`
be the finite category algebra of `C` and

```text
S=direct_sum_(X in ind A) k id_X.
```

Thus `Lambda=S direct_sum J`, and every composable tensor chain in
`J tensor_S ... tensor_S J` has length strictly smaller than
`|ind A|`.

For a right `Lambda`-module `M`, its normalized relative bar resolution is

```text
Q_n(M)=M tensor_S J^(tensor_S n) tensor_S Lambda,
```

with the usual alternating module-action and adjacent-multiplication
differential; use the left-handed analogue for left modules.  It is a
functorial projective resolution.  It is finite here because there are no
arbitrarily long radical chains.  Since `S` is semisimple, every `Q_n` is
exact in `M`; in particular it preserves pointwise split short exact
sequences and direct-sum labels.

This is the nonminimal model required for filtered work.  Minimal
Auslander/Iyama characteristics are deformation retracts of it, but they
should be taken only after all support and occurrence maps have been
assembled.

## 2. Derived hammock orthogonality

Fix an ordinary vertex `i`, with projective-injective pair `(P_i,I_i)`.  For
`E subset ind A`, regard

```text
B_E(P_i,-)
```

as the finite complex of covariant projective `C`-modules from
`2026-07-16-202951-codex-augmented-bar-realization-of-schur-pivots.md`.
Pointwise finite-dimensional duality gives a complex of contravariant
injectives.  Put

```text
T_E^i=Tot Q(D B_E(P_i,-)),                              (2.1)
```

using the contravariant relative projective resolution from Section 1.
There is a functorial quasi-isomorphism

```text
T_E^i -> D B_E(P_i,-).                                 (2.2)
```

The zeroth dual differential is

```text
D Hom(P_i,-) -> D B_1(P_i,-).
```

Under the natural evaluation isomorphism

```text
D Hom(P_i,M) = Hom(M,I_i),                             (2.3)
```

its kernel consists of those `g:M->I_i` for which `gf=0` for every map
`f:P_i->M` factoring through `add E`.  Therefore

```text
H^0(T_E^i)(M)
 =R_E^i(M)
 ={g in Hom(M,I_i): g [E](P_i,M)=0},                  (2.4)

H^r(T_E^i)(M)=D H_r(B_E(P_i,M))                       (r>0). (2.5)
```

Equation (2.4) upgrades claim 91's vector-space adjointness to a finite
projective complex, while (2.5) retains every mesh relation lost by taking
only the ideal quotient.  If `E` is quotient-closed, the augmented bar is
exact above degree zero, so `T_E^i` is a projective resolution of the actual
annihilator functor `R_E^i`.  The dual construction starting with
`B_E(-,I_i)` gives the covariant version.

No AR-realizability of a principal restriction is used: all functors and
all resolution terms live over the original directed category `C`.

## 3. Duality reverses the pivot filtration

Let `E=E_0 union {x}`.  The augmented-bar pivot sequence is

```text
0 -> B_(E_0)(a,b) -> B_E(a,b)
  -> Tot(L_x^(E_0)(a) tensor R_x^(E_0)(b))[1] -> 0.    (3.1)
```

It is pointwise split as a sequence of graded vector spaces: the splitting
is by whether a labelled bar chain contains `x`.  Duality reverses (3.1),
and exactness of the relative resolution preserves it.  With cohomological
conventions its new subcomplex is

```text
D Tot(L_x tensor R_x)[-1]
 =Tot(D R_x tensor D L_x)[-1].                         (3.2)
```

Consequently:

- the Q-shore quotient pivot becomes an S-shore subobject pivot;
- the two one-sided factors exchange order;
- the selected-support increment and the cohomological shift occur
  simultaneously; and
- iterated pivots retain the same cubical Koszul signs because both models
  come from the one support-multifiltered bar.

Thus the `k-1` term in the claim-110 cross identity is not an external
grading repair.  Its only viable chain-level source is the reversed shifted
pivot atom (3.2).  The same-grade RHS term must come from a wall subquotient,
not from another unshifted copy of the pivot atom.  This identifies the two
different homological roles of the two RHS summands without yet identifying
their gate predicates.

## 4. The common two-endpoint complex

Let the unit-column endpoint be the simple projective `omega=P_i`, and let
the unit-row endpoint be the simple injective `z=I_j`; `i` and `j` need not
coincide.  There are natural evaluation isomorphisms

```text
D Hom(P_i,M)=Hom(M,I_i),
D Hom(M,I_j)=Hom(P_j,M).                                (4.1)
```

Define the left- and right-dual models

```text
T_E^i=Tot Q(D B_E(P_i,-)),
U_E^j=Tot Q(D B_E(-,I_j)).                              (4.2)
```

Evaluation at the opposite endpoint gives two augmentations

```text
T_E^i(I_j) -> D B_E(P_i,I_j) <- U_E^j(P_i).            (4.3)
```

Both arrows are quasi-isomorphisms.  Resolving in both variables gives the
ordinary two-sided relative bar bicomplex, whose two augmentations refine
(4.3).  This supplies a canonical support-filtered quasi-isomorphism zigzag,
and the comparison is compatible with every support face and pivot sequence.

The three double-boundary Schur data are now parts of this single object:

```text
v_x   =chi B_E(P_i,x),
u_x   =chi B_E(x,I_j),
rho   =chi B_E(P_i,I_j).                                (4.4)
```

The left dual transports `v` toward the injective wall at `I_i`; the right
dual transports `u` toward the projective wall at `P_j`; and the corner in
(4.3) is their common crossed endpoint complex.  This is the categorical
meaning of retaining branching middle terms: for `i!=j`, the two paired
walls are interior objects, and their complete characteristics must be
totalized before they meet.

In particular, (4.3) supplies the genuine border maps that were absent from
the automatic-owner construction refuted in claim 69.  They are induced by
composition and the two bar augmentations, hence are invariant under basis
change and zero-bordered stabilization.  No all-ones incidence rule is
recomputed from a presentation.

## 5. Where Iyama's invertible pairs enter

For contravariant functors on `C`, the simple at a nonprojective object has
projective dimension two, with minimal resolution given by its AR mesh; the
projective boundary simples have smaller projective dimension.  Covariantly,
the analogous exceptional wall is the injective boundary.  These are exactly
the two walls visible in (4.2).

Minimalize a special presentation occurring in (2.1) or its covariant dual.
If the composition factors in radical layers `J^(0,n)` all have projective
dimension at least two, Iyama Proposition 6.2.1 makes that ladder invertible,
and Proposition 6.2 gives

```text
Tr(J^r L)=J^(n-r) M
```

together with the two transpose exact projective resolutions.  Hence every
such special wall-avoiding window in (4.2) has the required cross-shore
transport.  The hypothesis fails precisely when a projective or injective
wall simple enters; those factors must remain as boundary terms.

This is the correct use of Iyama's criterion.  It is not being applied to a
negative numerical Hom vector.  It is applied to the actual functorial
projective model of the dual bar.  Conversely, this note does not assert that
every gate-selected summand automatically forms one special invertible
window; proving the required aggregate decomposition is part of the
remaining gate below.

## 6. Mechanism controls

### Inward `A3`

For the mixed old/hammock clause, the relevant minimalization of (2.1) is the
old AR row

```text
0 -> 1 -> 2 -> 5 -> 0.
```

It retains the arrow map which distinguishes the bases `{5}` and `{2,5}`.
Thus the construction does not collapse to the unary support shadow already
refuted on this control.

### Hereditary `D4`

At the same-negative cap, the primitive bar differential is

```text
q:k^3 -> k^2,
q=[-1  1  0; -1  0  1],
```

with diagonal kernel.  Dualizing gives the exact transpose occurrence row;
minimalizing its two paired-wall resolutions produces the two labelled
injective-wall channels from claims 99 and 103.  The support square then
uses the identity on the unminimalized occurrence pair, as required by
claims 105--108.  Hence the present construction reproduces the already
certified diagonal and does not revive the refuted anti-diagonal chain lift.

These checks use the permanent matrices in
`data/op-invariance/d4_occurrence_ladder_diagonal.json` and the cap
identification in
`2026-07-16-203954-codex-d4-same-negative-bar-face-and-cap.md`.  They test the
mechanism, not a bounded family theorem.

## 7. Exact remaining gate

The raw cross-shore complex and all its support maps are now constructed.
The remaining statement is the following filtered boundary identification.

> For every base state in the two-endpoint reduction, the aggregate Q gate
> failure complex must be the wall-relative subquotient of `T_E^i`, and the
> two S complexes must be respectively (a) the reversed shifted pivot
> subcomplex (3.2) and (b) the surviving projective/injective-wall
> subquotient.  Under (4.3), their characteristic-cycle filtrations must be
> strict and their only Euler boundary terms must be exactly
>
> ```text
> Q'' and D1 and not(C1 and rho>=0 and C2),
> S'' and not C1,
> S'' and D1 and D2 and not(C1 and rho>=0).
> ```

Once this identification is proved, Iyama transports every wall-avoiding
window, claims 106--108 totalize the wall occurrences, and the long exact
sequence of (4.3) gives claim 110 with the required selected grading.

This is still OP-strength, but it is no longer an unspecified request for
cross-shore maps.  The sole gap is strict identification of the three logical
gate loci with the three already constructed filtered boundary subquotients.

## Correctness and adversarial audit

- `proved/agent`: finite functorial relative resolution, derived hammock
  orthogonality (2.4)--(2.5), reversal of the support-pivot sequence, and the
  common two-endpoint filtered quasi-isomorphism zigzag (4.3);
- `proved/literature` only conditionally at the stated windows: Iyama's
  invertible-pair transport under the exact specialness and `pd>=2`
  hypotheses;
- `open`: aggregate special-window decomposition, the three gate-subquotient
  identifications, strict Rees comparison after minimalization, claim 110,
  and OP.

The construction is direct-sum safe, retains right-module handedness and
kept-set grading, uses the actual differentials and occurrence labels, and
does not assume that a principal mesh restriction is AR-realizable.  The
fixed A3/D4 controls are used only to reject support-only and premature
minimalization interpretations.

## Proposed ledger changes

1. Add a claim after the augmented-bar claim for the finite filtered
   hammock-dual projective model, reversed pivot exact sequence, and common
   two-endpoint bar corner.
2. Replace “construct the boundary maps” by the narrower gate: identify the
   three Claim 110 predicates with the shifted-pivot and wall-simple
   subquotients of the constructed complex.
3. Record that Iyama invertible pairs apply only after this functorial bar
   construction and only on special `pd>=2` windows; the remaining wall
   factors are intended boundary terms, not failed Hom realizations.
