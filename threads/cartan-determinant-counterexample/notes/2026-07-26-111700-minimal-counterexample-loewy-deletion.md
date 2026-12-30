# Minimal counterexamples, vertex deletion, and Loewy peaks

Date: 2026-07-26T11:17:00+09:00
Agent: codex, with independent audits by internal agents
`minimal_counterexample_audit`, `rank3_matrix_audit`, and
`theorem_package_audit`
Status: proved/literature (the primitive deletion input); proved/agent
(minimal-counterexample and Loewy-peak consequences)

## Result

A split-basic counterexample having the least possible number of simple
modules is vertex-deletion critical: deleting any one primitive vertex gives
a corner of infinite global dimension.  It has no exceptional simple module,
its ordinary quiver is strongly connected, and it admits no nontrivial
stratifying idempotent reduction.

If such a minimal counterexample has global dimension at most three, then its
left and right Loewy-maximum vertex sets are disjoint.  At every vertex `i`
in either maximum set,

```text
dim_k Ext_A^2(S_i,S_i) >= 1,
det C(A)[hat i] = -1-dim_k Ext_A^2(S_i,S_i) <= -2.
```

For exactly three simples, the disjointness conclusion does not require
rank-minimality: every split-basic determinant-`-1` algebra of global
dimension at most three has disjoint left and right Loewy-maximum sets.
Consequently its Cartan matrix has at least two negative principal
`2 x 2` minors.  A peak with complementary determinant `-1` deletes to a
two-simple determinant-`-1` algebra of global dimension at most four; the
genuinely new rank-three branch has distinct left/right peaks whose
complementary determinants are at most `-2`.

These conclusions are independent of algebra dimension and of the
coefficient field within the split-basic scope.

## Primitive deletion

Let `A` be finite dimensional and split basic, let `e_i` be primitive, put
`f=1-e_i`, and set

```text
Gamma=fAf.
```

Suppose both `A` and `Gamma` have finite global dimension.  The strong
no-loop theorem gives

```text
Ext_A^1(S_i,S_i)=0.
```

The primitive-idempotent theorem of Ingalls--Paquette applies: the remaining
projective-dimension hypotheses are automatic from the two finite-global-
dimension assumptions, so `S_i` is self-orthogonal.  Equivalently,

```text
Ext_A^q(S_i,S_i)=0  for every q>0.
```

The Euler matrix `E=C(A)^(-T)` therefore has `E_(i,i)=1`.  Jacobi's
complementary-minor identity, together with the fact that `C(Gamma)` is the
principal matrix `C(A)[hat i]`, gives

```text
det C(Gamma)=det C(A) E_(i,i)=det C(A).       (1)
```

This is also the determinant conclusion of Paquette--Ingalls's Yoneda
deletion proposition.

It follows immediately that a split-basic counterexample minimal in the
number of simples satisfies

```text
gldim((1-e_i)A(1-e_i))=infinity
```

for every primitive vertex `i`: otherwise (1) would give a smaller
counterexample.  It also has no exceptional simple, since deleting an
exceptional primitive simple from a finite-global-dimension algebra leaves a
finite-global-dimension corner.

The relevant source statements are:

- Ingalls--Paquette, arXiv:1405.5429v2, Main Theorem and its
  finite-global-dimension specialization at
  `references/items/arxiv/1405.5429v2/source/arxiv-source.tex`, lines
  566--603; the self-orthogonal finite-global-dimension transfer is at lines
  423--427.
- Paquette--Ingalls, arXiv:1703.08725v2, the primitive case at
  `references/items/arxiv/1703.08725v2/source/arxiv-source.tex`, lines
  202--217 and 247--261, and the determinant deletion proposition at lines
  411--423.
- Yang Han's independent DG formulation, *Proper smooth local DG algebras
  are trivial*, Oberwolfach Report 10/2016, Theorem 1 and its proof outline
  in `references/derived/text/oberwolfach-report-2016-10.txt`, lines
  2205--2305.

## Strongly connected and recollement-critical core

Every strongly connected component `X` of an ordinary quiver is a full
convex subquiver.  For its vertex idempotent `e_X`, Green--Marcos's
homological-epimorphism theorem gives

```text
gldim(e_X A e_X)<=gldim(A).
```

Ordering the strongly connected components topologically makes `C(A)` block
triangular with diagonal blocks `C(e_XAe_X)`.  Hence

```text
det C(A)=product_X det C(e_XAe_X).
```

If `det C(A)=-1`, some component is itself a counterexample.  Thus a
rank-minimal counterexample is strongly connected.  In particular, it has
no source, sink, projective simple, or injective simple; every vertex lies on
an oriented cycle of length at least two.

The convex-subcategory input is Green--Marcos,
`references/items/arxiv/1703.04562v1/source/arxiv-source.tex`, lines
405--440.

Likewise, a nontrivial stratifying idempotent ideal gives a recollement by
two smaller split-basic outer algebras.  Finite global dimension descends to
both outer terms and their Cartan determinants multiply to `det C(A)`.
Rank-minimality therefore forbids every such ideal.  See
Angeleri Hügel--Koenig--Liu--Yang,
`references/items/arxiv/1310.3479v2/source/arxiv-source.tex`, lines
1047--1068, for the stratifying recollement, and Han--Qin,
`references/items/arxiv/1410.3223v2/source/arxiv-source.tex`, lines
630--654 and 811--824, for finite-global-dimension descent and determinant
factorization.

These reductions have sharp scope.  Finite global dimension need not descend
to an arbitrary corner or quotient, Cartan determinants do not factor across
an arbitrary vertex cut, and a one-sided projective idempotent ideal need not
be stratifying.  The primitive deletion theorem must not be iterated as a
multi-vertex theorem without checking its hypotheses.

## Terminal projectives force strict Loewy ascent

Consider a finite minimal projective resolution

```text
0 -> Q_d -> Q_(d-1) -> ... -> Q_0 -> M -> 0.
```

If an indecomposable `P_j` occurs in the terminal term `Q_d`, then some
indecomposable summand `P_h` of `Q_(d-1)` satisfies

```text
LL(P_h) >= LL(P_j)+1.                          (2)
```

Indeed, the terminal differential is injective and its image lies in
`JQ_(d-1)`.  If every summand of `Q_(d-1)` had Loewy length at most
`L=LL(P_j)`, then the restriction `P_j -> JQ_(d-1)` would kill the nonzero
module `J^(L-1)P_j`, since `J^LQ_(d-1)=0`.  This contradicts injectivity.

In particular, no globally Loewy-maximal projective can occur in a terminal
term.

## The Loewy-peak cofactor formula

Assume now that `gldim(A)<=3`.  For the minimal resolutions of the left
simples, let `B_q(s,j)` be the multiplicity of `P_j` in degree `q`.  The
Euler identity is

```text
B_0-B_1+B_2-B_3=C(A)^(-T).                    (3)
```

If `i` has maximal left-projective Loewy length, (2) makes the entire
`i`-th column of `B_3` zero.  Looplessness gives
`B_1(i,i)=0`, so the diagonal part of (3) is

```text
(C(A)^(-T))_(i,i)
  =1+B_2(i,i)
  =1+dim_k Ext_A^2(S_i,S_i).                  (4)
```

The same formula holds at a right-projective Loewy maximum by applying the
argument to `A^op`; the relevant inverse diagonal and self-Ext dimension are
unchanged.

If `det C(A)=-1`, the cofactor formula turns (4) into

```text
det C(A)[hat i]
  =-1-dim_k Ext_A^2(S_i,S_i) <= -1.           (5)
```

This immediately recovers the all-dimensional rank-two
`gldim(A)>3` theorem: a complementary rank-one Cartan minor is a positive
diagonal Cartan entry and cannot satisfy (5).

For a rank-minimal counterexample, equality `-1` in (5) is also impossible.
Equality would give zero self-Ext in degrees one, two, and three; higher
degrees vanish by the global-dimension bound.  Thus `S_i` would be
exceptional, contradicting primitive deletion criticality.  This proves the
sharper bound `det C(A)[hat i]<=-2` and says that every Loewy peak supports a
minimal self-relation.

## Common left and right peaks delete at the same bound

There is a second rank-generic consequence.  Suppose a vertex `i` is
simultaneously maximal for left and right projective Loewy length.  Applying
(2) on both module sides makes the `i`-th column and `i`-th row of `B_3`
zero.  Hence `Q_3(S_i)=0`, and the terminal second term of the resolution of
`S_i` cannot contain `P_i`.  Therefore

```text
B_2(i,i)=0,  (C(A)^(-T))_(i,i)=1.             (6)
```

Apply the exact functor `f(-)` to the resolution of `S_i`.  Looplessness
removes `P_i` from `Q_1(S_i)`, terminal maximality removes it from
`Q_2(S_i)`, and `Q_3(S_i)=0`.  The resulting exact sequence gives

```text
pd_Gamma(fAe_i)<=1.
```

For every other simple, applying `f(-)` to its resolution produces an exact
length-three complex whose degree-three term is projective over `Gamma` and
whose other terms have projective dimension at most one.  The standard
projective-dimension bound for an exact augmented complex gives

```text
gldim(Gamma)<=3.                               (7)
```

Equation (6) and Jacobi's identity again give
`det C(Gamma)=det C(A)`.

Thus a rank-minimal counterexample of global dimension at most three cannot
have a common left/right Loewy peak.  If `A` has exactly three simples, (7)
would make `Gamma` a two-simple determinant-`-1` algebra of global dimension
at most three, contradicting Claim 94.  Hence the peak sets are disjoint
even without assuming rank-minimality.  Both are nonempty, so (5) supplies
at least two negative principal `2 x 2` minors.

There is also a useful one-sided deletion bound.  If `i` is only assumed to
be a left peak and `(C(A)^(-T))_(i,i)=1`, then (4) gives `B_2(i,i)=0`.
Applying `f(-)` to the resolution of `S_i` now gives

```text
pd_Gamma(fAe_i)<=2.
```

In every other restricted length-three resolution the degree-three term is
projective and the remaining copies of `fAe_i` have projective dimension at
most two.  Hence

```text
gldim(Gamma)<=4,
det C(Gamma)=det C(A).                         (8)
```

The right-peak analogue follows from `A^op`.  Therefore a rank-three
global-dimension-three counterexample with a unit inverse diagonal at a peak
already produces a rank-two global-dimension-four counterexample.  Otherwise
every selected left and right peak has inverse diagonal at least two.

Finally, let `r` be a right peak and `l` a left peak in a strongly connected
rank-three candidate.  The zero `r`-th row of `B_3` gives
`pd S_r<=2`.  Projective dimension zero contradicts strong connectivity,
while projective dimension one is excluded by Zacharia's deletion theorem,
which would give a two-simple determinant-`-1` corner of global dimension at
most two.  Thus `pd S_r=2`.  Its terminal second term cannot contain the
left-maximal projective `P_l`, so

```text
B_2(r,l)=0,
(I-R-C(A)^(-T))(r,l)=0.                        (9)
```

This cross-peak zero is another all-dimensional restriction.  The deletion
input is Zacharia, `references/derived/text/zacharia-cartan-gldim-two.txt`,
lines 138--192.

## One-vertex repair equations

The peak formula gives a construction-level normal form.  Reorder a
left-maximal vertex `i` last and write

```text
C = [ B  u ]
    [ v' a ],

det B=-m.
```

Then (4) says

```text
m=1+dim_k Ext_A^2(S_i,S_i),
```

and `m>=2` for a rank-minimal counterexample.  The determinant condition is

```text
v' adj(B) u = 1-a m.                          (10)
```

Block inversion and the zero terminal Betti column give, away from the
diagonal,

```text
B_2(hat i,i)=adj(B)' v+R(hat i,i).            (11)
```

Here `R(s,i)` is the number of arrows from `s` to `i`, and
`R(s,i)<=v_s`.  Nonnegativity of `B_2` in (11) therefore forces

```text
v'(adj(B)+I)>=0,
u'v>=a m-1.                                   (12)
```

A right-maximal vertex satisfies the transposed cone condition

```text
(adj(B)+I)u>=0.                               (13)
```

Thus a minimal rank-three global-dimension-three counterexample would have
to attach a third vertex to a determinant-at-most-`-2`, infinite-global-
dimension two-vertex corner, satisfy the bilinear repair equation (10) and
the appropriate cone inequalities, and make its left and right Loewy peaks
different.  This is the theoretical construction target left by the result.

## Falsification boundary

The stored dimension-33 pair survivors were used only as a stress test.
They contain explicit abstract Betti systems satisfying the Euler,
coarse-capacity, Ext-transpose, and existing pair-relay conditions while
having disjoint left/right peaks.  Therefore those matrix-level conditions
alone cannot prove the full rank-three theorem.

The remaining all-dimensional obstruction is structural: understand the top
radical bimodule supported between the disjoint peak sets, or prove that the
required one-vertex repair cannot turn the negative corner's infinite
homology into a length-three resolution.  No dimension-33 profile
enumeration is used as evidence for this note.

## Canonical implications

- A minimal-rank split-basic counterexample is vertex-deletion critical, has
  no exceptional simple, is strongly connected, and has no nontrivial
  stratifying idempotent reduction.
- At global dimension at most three, its left/right Loewy peaks are disjoint
  and have complementary Cartan determinants at most `-2`.
- Every three-simple determinant-`-1` algebra of global dimension at most
  three has at least two negative principal `2 x 2` Cartan minors and
  disjoint left/right Loewy peaks.  Its unit-peak branch reduces to a
  two-simple counterexample of global dimension at most four; its genuinely
  new branch satisfies the cross-peak zero (9) and has peak minors at most
  `-2`.
- Replace a profile-by-profile rank-three attack by the disjoint-peak
  top-radical/one-vertex-repair problem.
