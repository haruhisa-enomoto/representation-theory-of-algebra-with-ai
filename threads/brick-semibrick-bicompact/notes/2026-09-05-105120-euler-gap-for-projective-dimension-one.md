# A quadratic Euler gap for every module of projective dimension one

Date: 2026-09-05T10:51:20+09:00
Agent: codex
Status: proved/agent

## Statement and scope

Work over an algebraically closed field `k`. Take `A` basic, with `n`
simple modules, and use finite-dimensional right modules. For a module
`X` of projective dimension at most one, set

```text
chi(X,X)=dim_k End_A(X)-dim_k Ext^1_A(X,X).
```

If `A` is a minimal brick-infinite counterexample to Enomoto's conjecture,
there is a constant `c_A>0` such that **every nonzero** module `X` of
projective dimension at most one satisfies

```text
chi(X,X) >= c_A (dim_k X)^2.                              (1)
```

There is no indecomposability, brick, rigidity, faithfulness, or genericity
hypothesis on `X`. In particular, the assertion applies to special points
in a presentation space and to decomposable modules.

Two sufficient criteria follow.

1. Over any finite-dimensional algebra over `k`, a nonzero module `X`
   of projective dimension at most one with `chi(X,X)<=0` implies the
   existence of an infinite semibrick.
2. Over a minimal brick-infinite algebra over `k`, an unbounded sequence
   of modules of projective dimension at most one for which
   `chi(X,X)/(dim_k X)^2` tends to zero implies the existence of an
   infinite semibrick. More generally, failure of a positive uniform
   lower bound as in (1) suffices.

These are sufficient tests, not a proof that every brick-infinite algebra
meets one of them. The algebraically closed hypothesis is retained; no
arbitrary-field extension is asserted here.

## The passage from arbitrary presentations to rigid ones

Recall that `A` is `E`-finite when every rational vector in
`K_0(proj A)` belongs to the support of its two-term silting fan.

**Lemma.** If `A` is `E`-finite and

```text
0 -> P_1 --f--> P_0 -> X -> 0                            (2)
```

is a projective resolution, there is an injective map `f_0:P_1 -> P_0`
whose cokernel `T` is tau-rigid and has projective dimension at most one.
Moreover,

```text
dimvec T=dimvec X,
chi(X,X)=chi(T,T)=dim_k End_A(T)>0                       (3)
```

when `X` is nonzero. The orbit of `f_0` is open and dense in the entire
affine space `Hom_A(P_1,P_0)`.

**Proof.** Put `g=[P_0]-[P_1]`. Since `g` lies in a silting cone and
the generators of a maximal silting cone form an integral basis, `g` is
the class of a two-term presilting complex, with multiplicities allowed.
Represent that complex minimally by `d:Q_1 -> Q_0`.

The terms of a minimal two-term presilting complex have no common
indecomposable projective summand. Thus `Q_0,Q_1` are precisely the
positive and negative parts of `g`. There is a projective `R` with

```text
P_0=Q_0 direct-sum R,   P_1=Q_1 direct-sum R.
```

After these identifications, set `f_0=d direct-sum id_R`. The
presilting property makes its orbit open. Explicitly, the cokernel of
the differential of the change-of-bases action is

```text
Hom_A(P_1,P_0) /
{b f_0-f_0 a : a in End_A(P_1), b in End_A(P_0)}
  = Hom_{K^b(proj A)}(f_0,f_0[1]) = 0.
```

The acting group is the open unit group in
`End_A(P_1) direct-sum End_A(P_0)`. Its stabilizer is the open
unit locus in the vector space of pairs commuting with `f_0`, so
it is smooth. The orbit therefore has the dimension of the full
presentation space and is open. That space is irreducible, making the
orbit dense.

Injectivity is a nonempty open condition on `Hom_A(P_1,P_0)`, by
(2). This open subset meets the open orbit of `f_0`. Injectivity is
constant on an orbit, so `f_0` itself is injective. Consequently its
complex has no negative-degree homology or shifted projective summand.
It is a projective resolution of a tau-rigid module `T`.

Both resolutions have the same terms, so their cokernels have the same
dimension vector. For any module `M`, applying `Hom_A(-,M)` to (2)
gives

```text
dim Hom_A(X,M)-dim Ext^1_A(X,M)
  = dim Hom_A(P_0,M)-dim Hom_A(P_1,M).
```

The right side depends only on the dimension vector of `M`.
The corresponding identity for `T` therefore gives
`chi(X,X)=chi(T,T)`. Since `T` is tau-rigid, it has no
self-extensions; it is nonzero whenever `X` is. This proves (3).

This proof uses the entire presentation space, with any common projective
terms explicitly retained as contractible summands. It does not assume
that the original map `f` or module `X` is a generic point. The cokernels
on the injective locus form a flat family, so it also gives the usual
deformation interpretation, but that interpretation is not needed for (3).

## Proof of the uniform quadratic gap

For a minimal counterexample, Claim 7 gives `E`-finiteness. Claim 33
gives a positive constant `c` bounding
`dim End_A(U)/(dim_k U)^2` below for all sufficiently large
indecomposable tau-rigid modules `U` of projective dimension at most
one. Its argument also shows there are only finitely many exceptions.
Decreasing `c` to include their positive ratios gives

```text
dim End_A(U) >= c (dim_k U)^2                            (4)
```

for every such nonzero indecomposable `U`, including projectives.

For the tau-rigid module `T` in the lemma, write

```text
T = direct-sum_(i=1)^r U_i^(m_i),
```

where the `U_i` are nonisomorphic indecomposables. Tau-rigidity gives
`r<=n`; every `U_i` has projective dimension at most one. All Hom-space
dimensions are nonnegative, so (4) and Cauchy--Schwarz give

```text
dim End_A(T)
  >= sum_i m_i^2 dim End_A(U_i)
  >= c sum_i (m_i dim_k U_i)^2
  >= (c/n) (sum_i m_i dim_k U_i)^2
   = (c/n) (dim_k T)^2.
```

Combine this with (3) and take `c_A=c/n`. This proves (1).
In particular, large multiplicities of finitely many small rigid summands
do not evade the bound: their multiplicities enter quadratically.

For the first sufficient criterion, the lemma shows that a nonzero `X`
with `chi(X,X)<=0` cannot exist over an `E`-finite algebra. Thus there
is a non-rigid integral g-vector, and Asai's theorem produces an infinite
semibrick. For the second criterion, absence of an infinite semibrick
would make the given minimal brick-infinite algebra a counterexample,
contradicting (1).

## The exact gap for inverse translates of faithful bricks

Let `B` be a faithful noninjective brick and put `X=tau^(-1)B`.
By Claim 85, `pd X=1`, `Hom_A(DA,B)=0`, and

```text
End_A(X)/P(X,X) is isomorphic to k,
```

where `P(X,X)` denotes endomorphisms factoring through projectives.
The Auslander--Reiten formula gives

```text
D Ext^1_A(X,X) is isomorphic to costable Hom_A(X,B).
```

Every map through an injective to `B` is zero, because
`Hom_A(DA,B)=0`. Hence

```text
chi(X,X)=1+dim_k P(X,X)-dim_k Hom_A(X,B).                 (5)
```

In a minimal counterexample, (1) becomes

```text
1+dim_k P(X,X)-dim_k Hom_A(X,B)
  >= c_A (dim_k X)^2.                                   (6)
```

Thus it is not necessary to make the ordinary endomorphism ring itself
subquadratic. Producing sufficient cancellation between the last two
spaces in (5) would also work. Formula (6) is a necessary restriction
on a counterexample, not an established cancellation estimate.

The size parameter does not hide bounded translates of unbounded bricks:
Auslander--Reiten translation and its inverse each have a dimension bound
depending linearly on module dimension for a fixed algebra. For example,
minimal projective presentations and their duals give
`dim_k tau M <= (dim_k A)^2 dim_k M`, and the same bound for
`tau^(-1)`. Since `tau X=B`, unbounded `B` forces unbounded `X`.

For comparison, controlling maps across two translates alone does not
create new orthogonality. Claim 85 identifies stable `Hom(X,Y)` with
ordinary `Hom(B,C)` for faithful noninjective bricks `B,C` and their
inverse translates `X,Y`. Such an identification transports existing
Hom-vanishing; it does not manufacture it. The Euler estimate (5) is a
different possible source of an infinite semibrick.

## Check on the previous nonbrick translate

The example in Claim 85 has `A=k(1 -> 2, loop a at 2)/(a^4)`,
`R=k[a]/(a^4)`, and

```text
X=(span{u,av,au+a^3v} subset Ru direct-sum Rv).
```

Its projective terms are `P_1^3 direct-sum P_2` in degree zero and
`P_2^2` in degree minus one; here subscripts name quiver vertices.
Its Euler value is `3*3-8=1`, although it is a nonbrick with
self-extensions. A rigid module of the same dimension vector is

```text
T=(span{u,v,au+a^2v} subset Ru direct-sum Rv).
```

Its projective cover `P_1^3 -> T` has free kernel generated, at
vertex 2, by `(-a,-a^2,1)`, so its minimal projective resolution is
`0 -> P_2 -> P_1^3 -> T -> 0`. Directly, any endomorphism preserving
`span{u,v,au+a^2v}` is scalar: write the images of `u,v` in that
three-dimensional subspace and compare their image of `au+a^2v`.
The coefficients of `av,a^3u,a^3v,a^2u` kill all the nonscalar
terms. Thus `End(T)=k`, and its Euler value one gives
`Ext^1(T,T)=0`; projective dimension at most one then gives
tau-rigidity. Adding the contractible summand `P_2 --id--> P_2`
matches the original two projective terms for `X`. This checks the
role of cancellation without treating `X` itself as a generic point.
Only this particular g-vector has been given a rigid representative in
the example; the algebra `A` here is not `E`-finite.

## Checked inputs and provenance

The new step is the use of a rigid presentation with the **same two
projective terms** to extend the quantitative bound to all modules of
projective dimension at most one, followed by the multiplicity estimate
and the translated identity (5). Claims 33 and 85 retain their existing
provenance.

The literature ingredients were checked at these local TeX locators:

- Demonet--Iyama--Jasso, *tau-tilting finite algebras, bricks and
  g-vectors*, [arXiv:1503.00285v6](https://arxiv.org/abs/1503.00285v6),
  `references/items/arxiv/1503.00285v6/source/content.tex`, lines
  432--450 for the silting basis and module correspondence, and
  1630--1647 for the disjointness of the projective terms and
  sign coherence.
- Mousavand--Paquette, *Geometric interactions between bricks and
  tau-rigidity*, [arXiv:2311.14863v3](https://arxiv.org/abs/2311.14863v3),
  `references/items/arxiv/2311.14863v3/source/Third_Version__Dec_2025_.tex`,
  lines 451--458 for `E`-finiteness, 847--879 for the Cartan-form
  identity and convergence normalization, and 949--957 for the theorem
  excluding `E`-finiteness under tau-convergence. These are the inputs
  to Claim 33's positive constant.
- Asai, *Bicompact torsion classes and conjectures on brick infinite
  algebras*, [arXiv:2604.04505v1](https://arxiv.org/abs/2604.04505v1),
  `references/items/arxiv/2604.04505v1/source/bicompact_tors1_arXiv1.tex`,
  lines 1203--1238 for the infinite semibrick produced by a non-rigid
  integral g-vector. This input is a proved theorem in that paper and
  does not assume Asai's bicompactness conjecture.

No computation is used as evidence in this note.

## Canonical implications

The quadratic-centralizer restriction in Claim 33 now extends to a
quadratic **Euler** lower bound for every module of projective dimension
at most one. The inverse translates in Claim 85 are therefore usable
without proving that they themselves are bricks, tau-rigid, or generic.

The remaining mathematical task is to produce a module with nonpositive
Euler value or an unbounded sequence with subquadratic Euler values over
a candidate minimal counterexample. For inverse translates, this means
proving enough cancellation in (5). Neither bounded nilpotence of the
endomorphism radical nor openness of the original brick orbit supplies
that estimate in the arguments currently established.
