# Dequêne--Roy's tilting-congruence conjecture is true

Date: 2026-08-20T16:45:55+09:00
Agent: Codex (GPT-5)

## Target and literature status

Dequêne--Roy, *Exact structures and maximal canonically Jordan recoverable
subcategories for modules over type A algebras*, arXiv:2509.25012v3,
Conjecture `conj:latticequotient` at `Further.tex:185`, asserts that for every
orientation `Q` of `A_n`, the relation `≈_{E_diamond}` on the tilting
representations is a lattice congruence and that the quotient is the Boolean
lattice `B_{n-1}`.  The source proves that the relation has exactly
`2^(n-1)` classes at `Further.tex:195-201` and describes them by endpoint
bipartitions.

The repository source catalog and current exact-title, exact-label, and
conjecture-phrase searches found no later exact settlement.  The proof below
uses standard tilting/torsion-class facts and the endpoint classification from
the source paper, but the detector argument is new.  In particular, this is
not a literature-only closure.

The tempting generalized-canopy shortcut is not valid.  Chatel--Pilaud prove
that the canopy is a lattice homomorphism for arbitrary-signature Cambrian
trees (`CambrianAlgebra.tex:566-592` in arXiv:1411.3704v2), but Pilaud explains
that outside the constant-signature case the relevant leaf implications are
not reversible (`tropicalCambrian.tex:592-603` in arXiv:1809.00719v1).
The proof therefore constructs the correct orientation-dependent Boolean
coordinates directly in the torsion lattice.

## Conventions

Write `X_[a,b]` for the thin indecomposable representation supported on the
interval `[a,b]`.  If `T` is a basic tilting representation, put

```text
F(T) = Fac(T).
```

For a hereditary algebra, `Fac(T)=T^{perp_1}`.  The map `T |-> F(T)`
identifies the tilting poset, up to the harmless order convention used for
right versus left mutation, with the principal interval

```text
L_Q = { torsion classes C in rep(Q) : Fac(I) subset C },
```

where `I` is the direct sum of the indecomposable injectives.  Indeed, every
`Fac(T)` contains all injectives.  Conversely, the support-tilting generator
of a torsion class containing all injectives has full support and hence is a
classical tilting representation.  Thus `L_Q` is a lattice interval in the
full torsion lattice.  Its meets are intersections and its joins are the
ordinary torsion-class joins.

## The directed-interval detectors

Fix `i` with `2 <= i <= n`.  Define an indecomposable `D_i` across the cut
between `i-1` and `i` as follows.

- If `(i-1) -> i`, let `r_i` be maximal such that
  `i <- (i+1) <- ... <- r_i`, and set `D_i=X_[i,r_i]`.
- If `i -> (i-1)`, let `l_i` be minimal such that
  `l_i -> ... -> (i-1)`, and set `D_i=X_[l_i,i-1]`.

The following three elementary facts are the local engine of the proof.

### Directed-interval lemma

For every interval `[a,b]`:

```text
if (i-1) -> i, then
    Ext^1(X_[a,b],D_i) != 0  iff  b=i-1;

if i -> (i-1), then
    Ext^1(X_[a,b],D_i) != 0  iff  a=i.
```

Every displayed nonzero Ext space is one-dimensional.  Moreover:

1. `Hom(J,D_i)=0` for every indecomposable injective `J`;
2. if `0 != Y proper-submodule D_i`, then `D_i/Y` is injective.

These statements follow by a componentwise calculation with thin interval
representations.  For completeness, in the first orientation the non-split
extensions are exactly

```text
0 -> X_[i,r_i] -> X_[a,r_i] -> X_[a,i-1] -> 0,
```

and in the second they are exactly

```text
0 -> X_[l_i,i-1] -> X_[l_i,b] -> X_[i,b] -> 0.
```

Maximality of the directed run rules out every other boundary pattern.  In
the first orientation, the nonzero proper submodules of `D_i` are
`X_[i,s]`, and

```text
D_i/X_[i,s] = X_[s+1,r_i]
```

is the injective at `s+1`.  In the second orientation, they are
`X_[s,i-1]`, and the quotient `X_[l_i,s-1]` is the injective at `s-1`.
The same two boundary-arrow checks give `Hom(J,D_i)=0`.  This is also an
immediate specialization of the interval morphism and extension descriptions
in `Quiver.tex:130-196` of the source paper.

## A unique maximum below each Boolean wall

Put

```text
U_i = {}^perp D_i = {X : Hom(X,D_i)=0}.
```

This is a torsion class: it is closed under quotients and extensions.  The
directed-interval lemma shows that it contains all injectives, so `U_i` lies
in `L_Q`, and it does not contain `D_i`.

It is the unique maximum among the elements of `L_Q` that avoid `D_i`.
Indeed, let `C` be such a torsion class and suppose that some `X in C` admits
a nonzero map to `D_i`.  Its image `Y` is a quotient of `X`, hence belongs to
`C`.  If `Y=D_i` there is already a contradiction.  Otherwise `D_i/Y` is
injective, hence also belongs to `C`, and extension closure applied to

```text
0 -> Y -> D_i -> D_i/Y -> 0
```

again gives `D_i in C`.  Therefore `C subset U_i`, as claimed.

Define

```text
c_i(C) = 1 if D_i in C, and 0 otherwise.
```

The map `c_i:L_Q -> B_1` preserves meets because meets are intersections.
It preserves joins because the elements avoiding `D_i` form the principal
ideal below `U_i`: two avoiding classes have an avoiding join, while a join
with a class containing `D_i` still contains `D_i`.  Consequently

```text
c=(c_2,...,c_n): L_Q -> B_{n-1}
```

is a lattice homomorphism.

## Its fibers are precisely the diamond-mutation classes

For a tilting representation `T`, let `B(T)` be the set of left endpoints
and `E(T)` the set of right endpoints of its indecomposable summands.  The
endpoint classification in Dequêne--Roy says that

```text
(B(T), E(T)+1)
```

is a bipartition of `{1,...,n+1}`, and two tilting representations are
`≈_{E_diamond}`-equivalent exactly when these bipartitions agree.  This is the
parameterization used in `Further.tex:195-201`, following the main results at
`TypeA3.tex:1257-1269`.

Since `Fac(T)=T^{perp_1}`, the Ext calculation above gives

```text
if (i-1) -> i, then  c_i(F(T))=1  iff  i in B(T);
if i -> (i-1), then  c_i(F(T))=1  iff  i notin B(T).
```

For example, in the first case `D_i` lies in `Fac(T)` exactly when no summand
of `T` ends at `i-1`; the endpoint bipartition says this is equivalent to
`i in B(T)`.  The second case is dual: `D_i` lies in `Fac(T)` exactly when no
summand begins at `i`.

Thus the vector `c(F(T))` and the endpoint set `B(T)` determine one another,
with a fixed coordinate complement prescribed by the orientation of each
edge.  The fibers of `c` are exactly the `≈_{E_diamond}`-classes.

The source paper proves that there are `2^(n-1)` endpoint classes.  Hence the
image of `c` has `2^(n-1)` elements and `c` is surjective onto `B_{n-1}`.
Fibers of a lattice homomorphism form a lattice congruence, and its quotient
is its image.  Therefore

```text
Tilt(Q) / ≈_{E_diamond}  is isomorphic to  B_{n-1}.
```

Passing to the dual order, if required by the paper's tilting-order
convention, changes neither the equivalence relation nor the conclusion,
since the dual of a Boolean lattice is Boolean.  For `n=1`, the coordinate
set is empty and both sides are the one-element lattice, so the conclusion
also holds.

## Exact finite audit

As a non-proof sanity check, QPA over `GF(2)` enumerated all orientations and
all basic tilting representations in types `A_4`, `A_5`, and `A_6`.  It
checked the congruence identities directly (respectively 14, 42, and 132
tiltings per orientation).  For every orientation of `A_5`, it additionally
checked the displayed Ext formula and that `{}^perp D_i` is the unique maximal
tilting torsion class avoiding `D_i`.  The proof above is field-independent
and does not depend on this finite audit.

## Canonical implications

- Conjecture `conj:latticequotient` of arXiv:2509.25012v3 is
  `proved/agent` at its full stated scope.
- The orientation-dependent directed intervals `D_i`, not the ordinary
  generalized canopy, give the Boolean quotient coordinates.
