# Large rigid semibricks do not give bicompact pairs in the diagonal-path family

Date: 2026-09-05T09:26:19+09:00
Agent: codex
Status: proved/agent, with the family identified in the literature

## Why this family matters

Mousavand--Paquette, *Brick infinite algebras admit infinitely many
non-tau-rigid bricks*, arXiv:2606.27063v2 (19 August 2026),
`Version_August2026.tex`, lines 451--487, add a rank-three family with
arbitrarily large finite semibricks whose members are rigid and pairwise
Ext-one orthogonal. The example is newer than this thread's previous
13 August checkpoint. It rules out bounding a semibrick by the number of
simple modules using only Hom- and Ext-one orthogonality.

We test its natural compact torsion class as an Asai candidate. The answer
is negative for the entire family, over every field, by an explicit
opposite-boundary calculation. This is an obstruction to this construction,
not a proof of Asai's conjecture for every torsion class of these algebras.

## The family and its finite semibrick

Fix `r>=2` and any field `k`. Let `A_r` have vertices `1,2,3`, arrows
`alpha_i:1->2` and `beta_i:2->3` for `1<=i<=r`, and relations
`beta_j alpha_i=0` for `i!=j`, with path products written as composition
of maps. Representations are left modules. Let `X_i` have dimension
`(1,1,1)`, with `alpha_i=beta_i=1` and all other arrows zero.

Each `X_i` is a brick. If `i!=j`, the equations at `alpha_i`, `alpha_j`,
and `beta_i` force every component of a map `X_i->X_j` to vanish.
Thus `{X_1,...,X_r}` is a semibrick. The following also verifies its
Ext-one assertions directly, without relying on the source's omitted
calculation.

Write the matrices of an extension `0->X_j->E->X_i->0` in upper
triangular form, and write `u_l,v_l` for the off-diagonal entries at
`alpha_l,beta_l`. For `i!=j`, the relation for the path with indices
`(p,q)`, `p!=q`, reads

```text
delta_(p,j) u_q + v_p delta_(q,i) = 0.
```

It forces `u_q=0` outside `{i,j}`, `v_p=0` outside `{i,j}`, and
`u_i+v_j=0`. The resulting three-dimensional solution space is exactly
the image of changing the splittings at the three vertices: its kernel
would be `Hom(X_i,X_j)=0`, so that image has dimension three. Hence the
extension splits. For `i=j`, the relations force `u_l=v_l=0` for
`l!=i`; the remaining two parameters are removed by changing vertex
splittings, whose kernel is the scalar endomorphism line. Thus

```text
Ext^1_A(X_i,X_j)=0   for every i,j.
```

These are calculations of extension matrices, not a finite enumeration.
They hold over every field and for all `r>=2`.

## The opposite class

Put `M=direct-sum_i X_i`, `T=T_A(M)`, and `F=M^perp`. A morphism
`X_i->Y` is uniquely determined by its vector at vertex 1. The only
conditions on that vector are that all `alpha_j` with `j!=i` kill it;
the relations automatically handle the equations at vertex 3. Therefore

```text
Hom_A(X_i,Y) ~= intersection_(j!=i) ker(alpha_j^Y),
F = {Y | intersection_(j!=i) ker(alpha_j^Y)=0 for every i}.
```

For each `t!=0` define `R_t` of dimension `(1,1,0)` by

```text
alpha_1=t,       alpha_2=...=alpha_r=1,       beta_i=0.
```

All `R_t` belong to `F`. Each is a brick, and the equations at
`alpha_2` and `alpha_1` show that

```text
Hom_A(R_s,R_t)=0   when s!=t.
```

There is also a torsion module of the same dimension: the quotient `Y_i`
of `X_i` obtained by killing its vertex-3 submodule has dimension `(1,1,0)`
and belongs to `T`. All representations of this dimension form the affine
space `k^r`, since the beta arrows and all relations vanish there.
Over an algebraically closed field, Asai's component-separation proposition
(arXiv:2604.04505v1, `bicompact_tors1_arXiv1.tex`, lines 1102--1121)
therefore already rules out bicompactness.

Here is a direct finite-cogenerator obstruction that explains the boundary.
For `N in F`, set

```text
U = {u in N_1 | alpha_2 u=...=alpha_r u and
                 beta_j alpha_2 u=0 for all j}.
```

For `r=2` the first equality imposes no condition. A morphism `R_t->N`
is a vector in the kernel of

```text
(alpha_1-t alpha_2)|_U : U -> N_2.
```

The map `alpha_2|_U` is injective: if it kills `u`, so do all
`alpha_j`, `j!=1`, and the defining condition `N in F` forces `u=0`.
If `U!=0`, choose a full-column-rank minor of `alpha_2|_U`. The matching
minor of `alpha_1-t alpha_2` is a nonzero polynomial of degree `dim U`,
with nonzero leading coefficient. Consequently there are only finitely
many `t` for which `Hom(R_t,N)!=0`. This is immediate also if `U=0`.

On the other hand, every `R_t` is relative simple in `F`: its only
nonzero proper submodule is `S_2`, and the quotient `S_1` does not belong
to `F`. If `F=F_A(N)=Filt(Sub N)`, a filtration of `R_t` with factors
in `Sub N` must therefore have just one nonzero step. Then `R_t` embeds
in a finite sum of copies of `N`, so `Hom(R_t,N)!=0`. An infinite field
gives a contradiction.

For a finite field, extend the hypothetical bicompact pair to its
algebraic closure using Claim 82. Its generators become the same `X_i`
over that infinite field, contradicting the preceding argument. Thus
**`T_A(direct-sum_i X_i)` is compact but not cocompact over every field**.

## Quotient detection and a general minimality restriction

The above example suggests checking quotient-supported overlaps before
attempting a large-boundary construction. The required transfer is elementary.
For any ideal `I` of a finite-dimensional algebra `A`, a bicompact pair
`(T_A(M),F_A(N))` restricts to the bicompact pair

```text
(T_{A/I}(M/IM), F_{A/I}(N[I])),
N[I]={n in N | In=0},
```

in `mod(A/I)`. Indeed, a torsion sequence of an `I`-annihilated module
stays in `mod(A/I)`. A filtration by quotients of finite sums of `M`
then factors through `M/IM`; dually a filtration by submodules of finite
sums of `N` factors through `N[I]`. These observations give the two
displayed equalities. Functorial finiteness also descends: if `T=Fac P`,
then its restriction is `Fac(P/IP)`.

In particular, assume `A` is a basic counterexample to Asai over an
algebraically closed field of minimum possible algebra dimension. If
`X in T` and `Y in F` are nonzero with equal dimension vectors, then

```text
ann_A(X) intersection ann_A(Y) = 0.
```

Otherwise they give the same numerical overlap in a proper quotient.
Its restricted pair is bicompact by the preceding argument and
functorially finite by minimality, contradicting Asai's numerical
disjointness theorem. Thus every numerical-overlap witness in a minimum
counterexample is jointly faithful. This is a necessary condition only;
faithful orthogonal pairs themselves do exist.

## Consequences for route selection

- The large rigid semibricks in the new source do not provide Asai
  counterexamples. Their proper quotients already expose an infinite
  opposite boundary.
- Enomoto's conjecture holds for these `A_r`: they have a two-arrow
  Kronecker quotient. This supplies an infinite semibrick over every field
  (closed-point regular simples over finite fields). Thus increasing `r`
  here does not approach a residual Enomoto counterexample.
- Neither the number of simples nor pairwise Ext-one rigidity bounds a
  finite semibrick in general. A proof using such a bound requires an
  additional hypothesis such as tau-rigidity of the whole direct sum.
- On the Asai side, a minimum counterexample must retain numerical overlap
  after every quotient-detection test: its equal-vector witnesses are
  jointly faithful. The present proof does not exclude that regime.

## Campaign checkpoint and source coverage

Neither campaign target is resolved. The scalar-extension theorem is the
strongest new general result of this restart. The present note closes a
separate construction and supplies quotient detection, without assuming the
old dependency-graph, weighted-line, or generic-module proofs.

The original Asai source remains at arXiv:2604.04505v1. Its forward-citation
helper was attempted twice on 2026-09-05; both attempts returned Semantic
Scholar HTTP 429 and OpenAlex HTTP 503, so that citation-graph check is
incomplete. Direct arXiv checks and focused public searches found no exact
settlement. The forward-citation helper for Enomoto's arXiv:2005.01626v1
completed both providers and returned 29 distinct citing records; these are
discovery leads, not 29 independently audited papers. Nasr-Isfahani's latest
version remains v3, which treats Enomoto's conjecture as open. The
Mousavand--Paquette v2 addition checked above supplies the new rigid-semibrick
example rather than a settlement.

On the Asai side, field descent and quotient detection still leave the
jointly faithful numerical-overlap case over an algebraically closed field.
On the Enomoto side, Asai's semibrick-extension theorem
(arXiv:2501.13476v3, `max_semibrick4_arXiv3.tex`, lines 278--319 and
476--574, checked directly) immediately builds an infinite semibrick from
a non-open brick. Thus a geometric argument that merely asks for such a
brick does not bypass the old obstruction: a surviving counterexample has
infinitely many brick orbits, all open in their components, in unbounded
dimensions. No argument here produces the required Hom-orthogonal family in
that regime, and the rigid-semibrick example prevents a general rank bound
from supplying it.
