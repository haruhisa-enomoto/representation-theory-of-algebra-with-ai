# Finite-projective-dimension Boundedness is exactly the oversized-presilting problem

Date: 2026-08-24T12:44:52+09:00
Agent: codex

Status: `proved/agent`.  The forward construction is the Chang--Tang
complex-to-module construction with its unused rank-equality hypothesis
removed; the converse is the standard minimal-projective-resolution
embedding into `K^b(proj)`.

## 1. Rank-defect transfer

Let `k` be algebraically closed, let `A` be a finite-dimensional basic
`k`-algebra, and let

```text
P in K^b(proj-A)
```

be a basic presilting complex.  Write `n=n(A)` and `m=|P|`.  Replace `P` by
the isomorphic direct sum of its minimal indecomposable complexes, shift it
into its smallest common support interval `[0,N]`, and suppose `m>n`.
Then `N>=1`: a basic complex concentrated in one degree is a basic
projective module and has at most `n` indecomposable summands.

Let `R_N` be the radical-square-zero line algebra on `N+1` vertices used by
Chang--Tang.  Applying their left-module construction to `A^op` and then
passing to opposites gives a finite-dimensional basic algebra

```text
C = (A^op tensor_k R_N)^op
```

and a right `C`-module `U=P+Q`, where `Q` is the sum of the `Nn`
contractible projective disk modules.  They satisfy

```text
n(C)          = (N+1)n,
|U|           = Nn+m,
|U|-n(C)      = m-n,
pd_C(U)       <= N,
Ext_C^r(U,U)  = 0 for every r>0.
```

Moreover, `Q`, hence `U`, is faithful.

### Proof

Chang--Tang identify modules over `A^op tensor R_N` with bounded complexes
of left `A^op`-modules and prove, for a complex `X` of projectives,

```text
Ext^r(X,Y) = Hom_{K^b}(X,Y[r])     (r>=1).
```

They also prove `pd(X)<=N`.  Their proof appears in
arXiv:2608.20722v1, TeX lines 369--570.  Consequently the presilting
condition gives all positive self-Ext vanishings for `P`; contractibility of
the disks gives `Ext^{>0}(P,Q)=0`; and projectivity gives
`Ext^{>0}(Q,U)=0`.

The indecomposable summands of a minimal complex remain indecomposable and
pairwise non-isomorphic when regarded as modules in the complex category.
None is a disk summand, because a nonzero minimal complex is not
contractible.  Thus adjoining the `Nn` pairwise non-isomorphic disks gives
the displayed formula for `|U|`.  The semisimple quotient calculation gives
`n(C)=(N+1)n`.  These are exactly the arguments in Chang--Tang, TeX lines
589--642; nowhere in these arguments is either `m=n` or non-generation of
`P` used.

Finally, their faithfulness proof uses only `N>=1`: the sum of the disks is
the projective module corresponding to all line vertices except the last,
and the final arrow detects the remaining vertex idempotent.  See TeX lines
644--685.  Passing to opposite algebras preserves all assertions and puts
the result in the repository's right-module convention.  Subtraction of the
two counting formulas gives the exact defect identity.

The non-generation argument in Chang--Tang is needed only to prove that the
rank-equality output is not tilting.  It is irrelevant to the Boundedness
transfer.

## 2. Converse

Let `A` be a finite-dimensional basic algebra over any field and let `U` be
a basic right `A`-module of finite projective dimension with
`Ext_A^{>0}(U,U)=0`.  Write

```text
U=U_1+...+U_m
```

with the `U_i` pairwise non-isomorphic and indecomposable.  Take the minimal
projective resolution `P_i` of each `U_i` and put `P=direct-sum_i P_i`.
The canonical equivalence from `K^b(proj-A)` to the perfect subcategory of
`D^b(mod-A)` identifies `P_i` with the stalk module `U_i`.  Hence the `P_i`
are pairwise non-isomorphic indecomposables and

```text
Hom_{K^b(proj-A)}(P,P[r])
  = Hom_{D^b(mod-A)}(U,U[r])
  = Ext_A^r(U,U)
  = 0
```

for every `r>0`.  Thus `P` is a basic presilting complex with `|P|=|U|`.
In particular, a finite-projective-dimension Boundedness counterexample
produces an oversized presilting complex over the same algebra.

Combining the two directions gives the exact existence equivalence:

> Over finite-dimensional algebras over an algebraically closed field, a
> finite-projective-dimension counterexample to the Boundedness Conjecture
> exists if and only if some basic presilting complex has more indecomposable
> summands than the algebra has simple modules.

The forward implication in this displayed equivalence is the converse just
proved; the reverse implication is the rank-defect transfer of Section 1,
which may change the algebra but preserves the positive defect exactly.

## 3. Orthogonal-extension mechanism

There is a direct way to turn a full-rank non-generating presilting object
into the required oversized one.  Let `E` be a basic presilting object in a
Hom-finite triangulated category, with `|E|=n`, and suppose that a nonzero
basic presilting object `X` lies in the total right orthogonal

```text
E^perp_Z = {Y : Hom(E,Y[i])=0 for every i in Z}.
```

Assume also that `Hom(X,E[j])=0` for all sufficiently large `j`, as holds
for bounded complexes over a finite-dimensional algebra.  Choose `t` so
negative that `Hom(X,E[j])=0` whenever `j> -t`.  Then, for `i>0`,

```text
Hom(E,X[t][i]) = 0,
Hom(X[t],E[i]) = Hom(X,E[i-t]) = 0.
```

Together with the two self-presilting conditions, this proves that
`E+X[t]` is presilting.  Orthogonality also ensures that `X[t]` is not a
summand of `E`, so it has more than `n` summands.

For the full-rank non-full exceptional-sequence input behind Chang--Tang,
the total right orthogonal is a nonzero phantom category.  Therefore the
campaign's sharp geometric subproblem is now:

> Find any nonzero presilting object in that phantom orthogonal.

It need not be exceptional, fully rigid, three-term, or one of the matrix
shapes searched previously.  A solution, followed by a sufficiently negative
shift and the rank-defect transfer, gives a faithful finite-pd Boundedness
counterexample.

## 4. Boundary and source checks

Aihara--Iyama prove that the indecomposable summands of a **silting** object
form a basis of the Grothendieck group and hence that all silting objects
have the same number of summands (arXiv:1009.3370v2, TeX lines 801--812).
Their theorem does not assert the corresponding upper bound for arbitrary
presilting objects.  Thus the oversized-presilting target is not excluded by
that rank theorem.

Enomoto's Boundedness Conjecture is the assertion that every basic
self-orthogonal module `U` satisfies `|U|<=|A|`
(arXiv:2301.13498v2, TeX lines 993--1001).  The transferred module above
violates precisely this inequality once an oversized presilting input is
found.

## Canonical implications

- Finite-projective-dimension Boundedness counterexamples and oversized
  presilting complexes are equivalent existence problems over
  finite-dimensional algebras over an algebraically closed field.
- The Chang--Tang construction preserves the summand defect exactly and
  supplies finite projective dimension, all-degree self-orthogonality, and
  faithfulness automatically.
- The Krah/Chang--Tang input yields a counterexample as soon as its nonzero
  phantom orthogonal contains any nonzero presilting object; an appropriate
  shift supplies all cross-orthogonality.
