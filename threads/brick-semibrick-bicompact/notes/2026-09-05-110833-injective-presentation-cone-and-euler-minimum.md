# A finite cone determines the minimum normalized Euler value

Date: 2026-09-05T11:08:33+09:00
Agent: codex
Status: proved/agent

## The cone and the minimum

Let `A` be a nonzero finite-dimensional basic algebra over an
algebraically closed field `k`, of arbitrary characteristic. Use right
modules, and let `P_1,...,P_n` be the indecomposable projectives. Let
`C_A` be the Cartan matrix whose `i`-th column is `dimvec P_i`.
Write `D=Hom_k(-,k)`, and define the finite set and rational polyhedral
cone

```text
D_A = {dimvec Q : Q is a quotient of the right module DA},
K_A = {g in R^n : g dot d >= 0 for every d in D_A}.
```

The set `D_A` is finite because its coordinates are bounded by those
of `DA`. Its members are realized quotient dimension vectors, not every
integer vector in that box. Equivalently, they are the dimension vectors
of left ideals of `A`, by duality.

Put

```text
q_A(g)=g^t C_A g,
l_A(g)=sum of the coordinates of C_A g,
Sigma_A={g in K_A : l_A(g)=1}.
```

Then the following hold.

1. For every integral `g`, membership in `K_A` is equivalent to the
   existence of a positive integer `N` and an injective map
   `P(Ng_-) -> P(Ng_+)`. Here `g=g_+-g_-` is the coordinatewise
   positive/negative decomposition and `P(v)=direct-sum_i P_i^(v_i)`.
2. `C_A g` is nonnegative and nonzero for every nonzero `g in K_A`.
   In particular, `Sigma_A` is a nonempty compact rational polytope.
3. The number

   ```text
   mu_A=min_{g in Sigma_A} q_A(g)
   ```

   is rational and is attained at a rational point. It is also the
   attained minimum

   ```text
   mu_A = min_{0!=X, pd X<=1}
     (dim End_A(X)-dim Ext^1_A(X,X))/(dim_k X)^2.           (1)
   ```

Consequently a sequence of modules of projective dimension at most one
whose normalized Euler values approach zero cannot escape through an
irrational unattained limit: some such module has nonpositive Euler value.
No minimality, rigidity, or brick hypothesis is used in (1).

## Saturated injective presentations

For the forward implication in (1) of the preceding list, observe that
`g in K_A` says precisely

```text
DA in overline T_g,
```

where `overline T_g` is the numerical torsion class defined by
nonnegativity of `g` on all quotient modules.

Asai--Iyama prove that for an integral weight `g` this numerical torsion
class is the union, over positive multiples `Ng` and presentations `f`
of that weight, of the classes

```text
overline T_f={M : Hom_A(f,M) is surjective}.
```

They also prove that the projective terms can be chosen with no common
indecomposable summand. Thus there are `N>=1` and
`f:P(Ng_-) -> P(Ng_+)` such that `Hom_A(f,DA)` is surjective.
The functor `Hom_A(-,DA)` is naturally vector-space duality, so `f`
is injective. This proves the required existence. The multiplier `N`
is part of the statement; saturation at `N=1` is not assumed.

Conversely, let `f` be such an injection and `X=coker f`. For a quotient
`Q` of `DA`, take `0 -> L -> DA -> Q -> 0`. Since `DA` is
injective and `pd X<=1`, the long Ext sequence gives
`Ext^1_A(X,Q)=0`. Applying `Hom_A(-,Q)` to the projective
resolution of `X` therefore gives

```text
N g dot dimvec Q = dim Hom_A(X,Q) >= 0.
```

Thus `g in K_A`.

The same necessity proof applies to any projective resolution of any
module of projective dimension at most one, including resolutions with
common projective terms. In particular its g-vector belongs to `K_A`.

## The normalization is compact

For rational `g in K_A`, clear denominators and use the injection just
constructed. Its cokernel has dimension vector a positive multiple of
`C_A g`, so `C_A g>=0`. Rational points are dense in the rational
polyhedral cone `K_A`; hence the same inequality holds for real `g`.

Suppose `K_A intersect ker C_A` contained a nonzero real vector. This
intersection is a rational polyhedral cone, so it would contain a nonzero
rational vector. Clearing denominators and applying the injection theorem
would give an injection between projectives of equal dimension vectors.
It would be an isomorphism. But its source and target have no common
indecomposable summand, so both would have to be zero, a contradiction.
Therefore

```text
K_A intersect ker C_A={0}.
```

It follows that `l_A` is strictly positive on `K_A` away from zero.
Its minimum on the intersection of `K_A` with the Euclidean unit sphere
is positive. Consequently the section `l_A=1` is bounded; it is also
closed and rational polyhedral. It is nonempty since every nonnegative
coordinate vector lies in `K_A` and can be normalized.

## Rational attainment of a quadratic minimum

Here is the elementary optimization fact needed for (1). A rational
quadratic form on a nonempty compact rational polytope attains its minimum
at a rational point, even when the form is indefinite on the ambient space.

Let `z` be a minimum point, and let `F` be its smallest face. Then `z`
lies in the relative interior of `F`. Write the affine span of `F` as
`H x=b`, with rational `H,b`, and write the form as `x^t S x` for a
symmetric rational matrix `S`. Stationarity along this affine span says

```text
2 S z=H^t lambda,   H z=b
```

for some real `lambda`. This is a consistent rational linear system.
Rational solutions are dense in its real solution space, so there is a
rational solution `z'` sufficiently close to `z` that `z'` remains in
the relative interior of `F`.

The quadratic form is constant on this affine solution space. Indeed,
for two solutions with difference `h`, we have `Hh=0` and
`2Sh in im H^t`. Thus `h^t S h=0` and `z^t S h=0`, giving
`q(z+h)=q(z)`. Therefore `z'` is a rational global minimum point.
Apply this with `S=(C_A+C_A^t)/2` and the polytope `Sigma_A`.

## Attainment by a module

For any nonzero `X` of projective dimension at most one, its projective
resolution gives

```text
dimvec X=C_A g_X,
chi(X,X):=dim End_A(X)-dim Ext^1_A(X,X)=q_A(g_X).
```

The preceding necessity argument gives `g_X in K_A`. Normalizing by
`dim_k X=l_A(g_X)` proves that the left side of (1) bounds every
module ratio below.

Conversely, choose a rational minimum point `z in Sigma_A`, and choose
an integer `d>=1` with `dz` integral. The saturated injection theorem
gives a module `X` of projective dimension at most one whose resolution
has class `Nd z`, for some positive integer `N`. Its dimension is
`Nd`, so

```text
chi(X,X)/(dim_k X)^2 = q_A(z)=mu_A.
```

The module is nonzero. This proves both equality and attainment in (1).

## Consequences for E-finiteness and infinite semibricks

If `A` is `E`-finite, the rigid-presentation lemma proved in
[`2026-09-05-105120-euler-gap-for-projective-dimension-one.md`](2026-09-05-105120-euler-gap-for-projective-dimension-one.md)
shows that every nonzero module `X` of projective dimension at most one
has strictly positive `chi(X,X)`: its presentation has a rigid
representative with the same two projective terms, and its Euler value
is the positive endomorphism dimension of that representative's cokernel.
Applying this to the module attaining (1) gives `mu_A>0`. Hence

```text
chi(X,X) >= mu_A (dim_k X)^2                             (2)
```

for every module `X` of projective dimension at most one. Minimal
brick-infinitude is unnecessary for this uniform gap. This proof also
does not use the tau-convergence theorem underlying Claim 33.

Conversely, `mu_A<=0` gives a nonzero module with nonpositive Euler
value, so `A` is not `E`-finite. A non-rigid integral g-vector then
gives an infinite semibrick by Asai's theorem. Thus each of the following
is a sufficient condition for an infinite semibrick over an arbitrary
finite-dimensional algebra over an algebraically closed field:

- a nonzero real vector `g in K_A` with `q_A(g)<=0`;
- failure of a positive uniform lower bound on the normalized Euler
  values of nonzero modules of projective dimension at most one;
- an unbounded sequence of such modules with
  `dim End_A(X)=o((dim_k X)^2)`.

For the last assertion, `chi(X,X)<=dim End_A(X)` implies `mu_A<=0`.
The first assertion admits a rational witness by rational attainment.

For faithful noninjective bricks and their inverse translates, Claim 85
and the Auslander--Reiten formula retain the identity

```text
chi(tau^(-1)B,tau^(-1)B)
  =1+dim P(tau^(-1)B,tau^(-1)B)-dim Hom_A(tau^(-1)B,B),
```

where `P(-,-)` denotes maps through projectives. Under `E`-finiteness,
(2) now bounds this difference without any minimality assumption.

## What a finite certificate requires

Once the realized set `D_A` and the Cartan matrix are known, the
remaining numerical problem is rational quadratic optimization on the
compact rational polytope `Sigma_A`. One can inspect its finitely many
faces, solve the rational stationarity systems above, and retain feasible
solutions; some face contains a global minimum. A nonpositive rational
value certifies `mu_A<=0` and hence an infinite semibrick.

This does not supply an efficient algorithm for finding all realized
quotient dimension vectors of `DA`, or an a priori multiplier `N` for
the module witness. The existence of those vectors and the saturation
step are mathematical conditions in the certificate, not claims of a
completed computation.

Positive `mu_A` does not imply brick-finiteness. For every self-injective
algebra, modules of finite projective dimension are projective; the cone
theorem therefore gives `K_A=R^n_{>=0}`. Since a Cartan matrix has
nonnegative entries and positive diagonal, `q_A` is strictly positive on
this cone away from zero, giving `mu_A>0`. Self-injective brick-infinite
examples exist: the trivial extension of the Kronecker algebra is
symmetric and has the Kronecker algebra as a quotient. Thus positivity
alone cannot settle Enomoto for an arbitrary algebra. Whether a minimal
brick-infinite algebra must admit a nonpositive point in `K_A` is not
proved here.

For an explicit normalization check, that trivial extension has Cartan
matrix `[[2,2],[2,2]]`. On its cone, `l_A(g)=4(g_1+g_2)` and
`q_A(g)=2(g_1+g_2)^2`, so `mu_A=1/8` despite brick-infinitude.

## Source checks

The saturated-cone input is a specialization of Asai--Iyama,
*Semistable torsion classes and canonical decompositions in Grothendieck
groups*, [arXiv:2112.14908v3](https://arxiv.org/abs/2112.14908v3).
The local source is
`references/items/arxiv/2112.14908v3/source/arxiv-source.tex`:

- lines 402--406: arbitrary algebraically closed field and right modules;
- lines 593--605: numerical torsion classes defined by all quotients;
- lines 1093--1111: the surjectivity description of `overline T_f`;
- lines 1595--1616: removal of common projective summands;
- lines 1625--1644: the union over positive multiples and presentations.

Fei's *Tropical F-polynomials and General Presentations*,
[arXiv:1911.10513v6](https://arxiv.org/abs/1911.10513v6), gives the
same cone input through tropical F-polynomials: local source
`references/items/arxiv/1911.10513v6/source/tropical-F-general-P-2-15-2023.tex`,
lines 742--753 and 1235--1252. Its standing characteristic-zero
assumption is at lines 498 and 523. The Asai--Iyama statement is used
here to cover positive characteristic as well.

For the infinite-semibrick implication, Asai, *Bicompact torsion classes
and conjectures on brick infinite algebras*,
[arXiv:2604.04505v1](https://arxiv.org/abs/2604.04505v1), local source
`references/items/arxiv/2604.04505v1/source/bicompact_tors1_arXiv1.tex`,
lines 1203--1238, proves that a non-rigid integral g-vector supplies an
infinite semibrick. This does not assume the bicompactness conjecture.

The new arguments here are the rational attainment and module realization
of the normalized minimum, and the resulting uniform and nonpositive-Euler
criteria. No computation is used as evidence.

## Canonical implications

Claim 86's uniform Euler bound extends from minimal counterexamples to
all `E`-finite algebras over algebraically closed fields. Its asymptotic
criterion no longer requires minimality: it implies a single nonpositive
Euler witness. Claim 87 records the independent finite-cone and attained-
minimum construction.

The remaining step in this numerical route is to force `mu_A<=0` for
an appropriate brick-infinite quotient, or to find another mechanism when
that test is positive. The construction does not establish that step and
does not resolve either campaign conjecture.
