# Loewy dismantling and singular peak repair in global dimension three

Date: 2026-07-26T11:51:02+09:00
Agent: codex, with independent audits by internal agents
`low_gldim_rank_theory` and `repair_homology_attack`
Status: proved/agent, using the cited derived-quotient and Koszul-duality
theorems

## Result

There are two sharply different outcomes when a projective of maximal Loewy
length is deleted from a split-basic algebra of global dimension at most
three.

If a vertex is simultaneously a left and right Loewy maximum, deletion
preserves both the Cartan determinant and the bound `gldim<=3`.  Iterating
this gives an all-rank positive class: every two-sided-Loewy-dismantlable
algebra of global dimension at most three has Cartan determinant one.  In
particular this holds when the algebra has an anti-automorphism fixing every
primitive vertex.

At a one-sided left peak `i`, put

```text
Gamma=(1-e_i)A(1-e_i),
M=(1-e_i)Ae_i,
b=dim_k Ext_A^2(S_i,S_i).
```

Then the minimal `Gamma`-Betti vectors of `M` satisfy the exact recurrence

```text
beta_(n+1)(M)=b beta_n(M)  for every n>=2.          (1)
```

If `det C(A)=-1`, the complementary determinant is

```text
det C(Gamma)=-(b+1).                                (2)
```

The branch `b=0` is a safe deletion to a finite-global-dimension algebra.
In the branch `b>=1`, `M` has infinite projective dimension,

```text
M[-1] isomorphic to M^b
```

in the singularity category of `Gamma`, and its class generates the cyclic
group

```text
coker C(Gamma) isomorphic to Z/(b+1).
```

In the branch `b>=1`, if the singularity category of `Gamma` is Hom-finite,
then necessarily `b=1`: the corner determinant is `-2` and `M` is a
nonzero period-one singular object.  Thus a corner determinant at most
`-3` forces a non-Hom-finite singularity category and exact exponential
Betti growth.

There is also a bimodule-level strengthening.  Put

```text
N=e_iA(1-e_i),   a=dim_k(e_iAe_i).
```

Let

```text
K=ker(N tensor_Gamma M -> e_iAe_i).
```

For `b>=0`,

```text
dim K=b,
Tor_q^Gamma(N,M) isomorphic to K^(tensor_k(q+1))
  for q>=1.                                         (3)
```

The multiplication image is `rad(e_iAe_i)`, so

```text
dim(N tensor_Gamma M)=a-1+b.                        (4)
```

These conclusions are independent of algebra dimension and coefficient
field.

## Common peaks and a positive class

Call `i` a two-sided Loewy peak when

```text
LL(Ae_i)=max_j LL(Ae_j),
LL(e_iA)=max_j LL(e_jA).
```

Claim 181 proves that, for `f=1-e_i`,

```text
gldim(fAf)<=3,
det C(fAf)=det C(A).                                (5)
```

No determinant hypothesis is used here.  The left and right peak conditions
annihilate respectively the `i`-th column and row of the third Betti matrix.
The resolution of `S_i` therefore stops in degree at most two, its terminal
second term cannot contain `Ae_i`, and the inverse Cartan diagonal at `i`
equals one.  Restriction by `f` gives `pd_(fAf)(fAe_i)<=1`; restricting the
other simple resolutions gives the global-dimension bound in (5), while
Jacobi's identity gives determinant preservation.

Say that `A` is *two-sided-Loewy-dismantlable in degree three* if one can
repeatedly delete a two-sided peak until only one vertex remains.  Repeated
use of (5) reduces its determinant to that of a one-simple
finite-global-dimension split-basic algebra.  The latter has no loop, hence
zero radical, and Cartan matrix `[1]`.  Therefore

```text
gldim(A)<=3 and A dismantlable  imply  det C(A)=1.  (6)
```

If `A` has an anti-automorphism `sigma` fixing every primitive idempotent,
then

```text
sigma(J^q e_i)=e_i J^q.
```

Left and right projective Loewy lengths agree vertexwise, so every left
maximum is a two-sided peak.  The anti-automorphism restricts after each
deletion.  Such an algebra is therefore dismantlable and satisfies (6).
The vertex-fixing condition is material: an anti-automorphism that only
permutes the vertices need not supply a primitive common peak.

## The restricted peak resolution

Let `i` now be only a left Loewy peak.  Write its minimal resolution as

```text
0 -> Q_3 -> Q_2 -> Q_1 -> Ae_i -> S_i -> 0.
```

The strong no-loop theorem removes `Ae_i` from `Q_1`.  Terminal Loewy
ascent removes `Ae_i` from `Q_3`, and its multiplicity in `Q_2` is

```text
b=dim_k Ext_A^2(S_i,S_i).
```

Applying the exact functor `f(-)` gives

```text
0 -> U_3 -> U_2 direct-sum M^b -> U_1 -> M -> 0,   (7)
```

where all `U_q` are projective over `Gamma`.

Let `K=ker(U_1 -> M)`.  Dimension shifting in the two short exact
sequences cut out of (7) gives, for every `Gamma`-module `X` and `n>=2`,

```text
Ext_Gamma^(n+1)(M,X)
  isomorphic to Ext_Gamma^n(M,X)^b.                 (8)
```

Taking `X` through the simples proves (1).  Killing projectives in the
singularity category gives

```text
M[-1] isomorphic to M^b.                            (9)
```

The restricted resolutions of all the other `A`-simples show additionally
that

```text
D_sg(Gamma)=thick(M).                               (10)
```

Thus `b=0` makes `M` perfect, makes the whole singularity category vanish,
and gives `gldim(Gamma)<infinity`.  If `det C(A)=-1`, Claim 181 gives (2).
For `b>=1`, the nonunit determinant makes `Gamma` singular, so (10) makes
`M` nonzero in its singularity category.

The right-peak statement is obtained from `A^op`, with the right
`Gamma`-module `e_iAf`.

## Exact Cartan cokernel

Reorder the peak last and write

```text
C(A)=[ B  u ]
     [ v' a ],       B=C(Gamma),   det B=-(b+1).
```

The vector `u` is the composition vector of `M`.  The determinant equation
is

```text
v' adj(B)u=1-a(b+1).                                (11)
```

The group `Z^(n-1)/B Z^(n-1)` has order `b+1`.  If `tu=Bz`, multiplying
by `v' adj(B)` and using (11) shows that `b+1` divides `t`.  Therefore
`[u]` has exact order `b+1` and generates the whole cokernel.  Dually,
`[v]` generates `coker B'`.

Under

```text
K_0(D_sg(Gamma))=coker C(Gamma),
```

equation (9) decategorifies to `(b+1)[M]=0`, and (11) proves that this is
the exact order.

## Hom-finite and radical-square-zero corners

Suppose `b>=1` and `D_sg(Gamma)` is Hom-finite.  Put `X=M` in that
category.  From `X isomorphic to X^b[1]`,

```text
dim End(X)=dim End(X^b)=b^2 dim End(X).
```

The identity makes the finite dimension on the right positive, hence
`b=1`.  Finite-dimensional Iwanaga--Gorenstein algebras have Hom-finite
singularity categories by the Buchweitz--Happel equivalence; see
Xiao-Wu Chen, arXiv:1104.4006v1,
`references/items/arxiv/1104.4006v1/source/arxiv-source.tex`, lines
85--98.  Consequently a singular Iwanaga--Gorenstein peak corner must
have determinant `-2` and the period-one generator required by (9).

There is a more explicit restriction when `Gamma` has two simples and
radical square zero.  Let `H` be its arrow matrix, so

```text
det C(Gamma)=det(I+H).
```

The branch `b=0` would make `Gamma` finite global dimension.  Its
radical-square-zero quiver would then be acyclic, forcing
`det(I+H)=1`, contrary to (2).  Hence `b>=1` in this specialization.
After the first syzygy, projective Betti vectors evolve by `H`.  Equation
(1) supplies a nonzero eigenvector of `H` with eigenvalue `b`.  If the
other eigenvalue is `lambda`, equations (1)--(2) give

```text
(1+b)(1+lambda)=-(1+b),
lambda=-2,
trace(H)=b-2.
```

Thus `b>=2`; the determinant-`-2` period-one branch is impossible for a
radical-square-zero two-simple corner.  If that corner is also loopless,
then `trace(H)=0`, so

```text
b=2,
det C(Gamma)=-3,
```

and its two opposite arrow multiplicities are, up to interchange,

```text
(1,4), (2,2), or (4,1).                             (12)
```

This restriction is sharp at the corner level.  For the radical-square-zero
two-vertex algebra with two arrows in each direction,

```text
C(Gamma)=[[1,2],[2,1]],
Omega(S_1 direct-sum S_2)
  isomorphic to (S_1 direct-sum S_2)^2.
```

Its Cartan cokernel is generated by `[(1,1)]` and has order three.  Thus
isolated corner arithmetic and singular replication alone cannot rule out
the rank-three repair.

## Free-tensor derived quotient

The stronger bimodule formula (3) comes from the derived quotient.  Let

```text
Q=A /^L AfA.
```

Finite global dimension gives no loop at `i`, so `A/AfA` is `k`.  At a
left peak the self-Ext groups of `S_i` are

```text
Ext_A^*(S_i,S_i)=k in degree 0, V in degree 2,
V=Ext_A^2(S_i,S_i),
```

and zero otherwise.  A strictly unital minimal `A_infinity` model has no
nonunit higher products: a product on degree-two inputs would land in an
absent degree, while higher products containing a unit vanish.  Hence the
derived endomorphism algebra is formal with square-zero cohomology
`k direct-sum V[2]`.

Booth's derived-quotient Koszul duality identifies the Koszul dual of `Q`
with the derived endomorphism algebra.  Since `Q` is connective,
cohomologically locally finite, and has `H^0(Q)=k`, the double-dual theorem
applies.  The square-zero model is 2-coconnective, so its Koszul dual is
the ordinary, not completed, cobar algebra.  Therefore, up to the harmless
opposite convention,

```text
Q is quasi-isomorphic to T_k(V^*[-1])
```

with zero differential.  Booth formulates the module statement on the
right; for the present left-simple convention apply it to `A^op` and then
take opposites.  Word reversal identifies the opposite tensor algebra with
the same tensor algebra, including the usual graded signs.

The exact source inputs are:

- Booth, *The derived deformation theory of a point*,
  arXiv:2009.01590v2,
  `references/items/arxiv/2009.01590v2/source/part1.tex`, lines 675--716
  for any-field Koszul duality and the ordinary cobar model, lines 833--838
  for the double-dual theorem, and lines 1590--1603 for the derived-quotient
  duality.
- Booth, *Singularity categories via the derived quotient*,
  arXiv:2003.05439v2,
  `references/items/arxiv/2003.05439v2/source/singcats.tex`, lines
  337--339 for the any-field scope, 420--450 for the cellularization/Tor
  model, and 452--462 for the exact cohomology indexing.

The latter cohomology formula gives

```text
H^(-1)(Q)=ker(Af tensor_Gamma fA -> A),
H^(-q-1)(Q)=Tor_q^Gamma(Af,fA)  for q>=1.
```

As modules over `Gamma`,

```text
Af=Gamma direct-sum N,
fA=Gamma direct-sum M.
```

Multiplication is an isomorphism on every tensor summand containing
`Gamma`; positive Tor sees only `(N,M)`.  Comparing with the tensor-dg-
algebra model gives (3).  Finally,

```text
e_iAe_i/e_iAfAe_i isomorphic to A/AfA isomorphic to k,
```

so the multiplication image is the radical and (4) follows.

## Canonical implications

- At `gldim<=3`, two-sided-Loewy-dismantlable and vertexwise
  self-opposite algebras are automatic determinant-one classes.
- A one-sided determinant-`-1` peak is either a safe unit deletion or a
  singular repair with exact geometric Betti and Tor growth.
- A peak minor at most `-3` forces a non-Hom-finite corner singularity;
  a Hom-finite singular corner must have determinant `-2` and a period-one
  generator.
- In rank three, the remaining problem is to make the left and right
  singular repairs compatible through the same top radical bimodule.
