# Coherence and a progenerator do not imply dualizingness

Date: 2026-10-08T21:10:03+09:00
Agent: /root

The owner asked whether the injective cogenerator can be omitted from the
previous coherence criterion, retaining a finite exact projective generator.
The answer is negative. The ordinary Kronecker preprojective category gives
an elementary counterexample, even with actual kernels and cokernels.
The assembled argument has status proved/agent; it is not independently
audited or owner-checked. No novelty claim is made.

## Category and standard module facts

Let k be algebraically closed, let Q be the two-arrow quiver 1 ⇒ 2, and
let A be its path algebra, using left representations with the displayed
arrow direction. Let P_n, n≥0, be the preprojective indecomposable with
dimension vector (n,n+1). Concretely its two maps k^n→k^(n+1) are the first
and last coordinate inclusions. Set

```text
E = add{P_n : n≥0},
```

with the exact structure inherited from mod A. Objects are finite sums.
The standard Kronecker classification says that every finite module is a
direct sum of preprojective, regular and preinjective parts. The relevant
Hom identities, obtained from their usual matrices, are

```text
Hom(regular or preinjective, preprojective) = 0,
dim_k Hom(P_n,P_m) = max{m-n+1,0}.
```

For a primary source for the classification and concrete matrices, see
Csaba Szántó and István Szöllősi, *Preinjective subfactors of preinjective
Kronecker modules*, arXiv:1309.4710v1,
https://arxiv.org/abs/1309.4710v1. The local source is
`references/items/arxiv/1309.4710v1/source/arxiv-source.tex`, lines 288–392.
The source numbers the vertices oppositely, so its vector (n+1,n) is our
(n,n+1). It identifies P_0,P_1 as the projectives and explicitly states
extension closure. The Hom identities above are the elementary matrix
consequences used here, not an attribution of this entire counterexample
package to that paper.

## Resolving category and finite exact projective generator

Let T be the class of finite regular and preinjective modules. Classification
and Hom separation identify E with T^perp_0, where this notation means
Hom(T,X)=0 for every T in T. Indeed, a regular or preinjective summand of X
would give a nonzero inclusion into X. A right Hom-orthogonal class is
closed under submodules and extensions. E contains P_0 and P_1, hence all
ambient projectives, so E is resolving.

For X in E, an ambient projective cover has its kernel in E. Therefore
P=P_0⊕P_1≅A is an exact projective generator. Conversely, a relative
projective splits its projective cover, so Proj(E)=add P. The category is
skeletally small, k-linear, Hom-finite and idempotent-complete.

## Actual kernels and cokernels

Submodule closure gives actual kernels inherited from mod A. For any
M in mod A choose its decomposition M=M_pp⊕M_r⊕M_pi. Hom separation shows
that the projection M→M_pp is universal for maps from M into E. Thus the
inclusion E→mod A has a left adjoint L, with L(M)≅M_pp; the universal
property supplies functoriality without needing functorial decompositions.

If f:X→Y lies in E, its categorical cokernel in E is

```text
Y → coker_mod A(f) → L(coker_mod A(f)).
```

The cokernel universal property follows directly from the adjunction.
Thus E has actual kernels and cokernels, and in particular weak kernels
and weak cokernels. The categorical cokernel can differ from the ambient
cokernel. These statements do not assert that E is abelian or that every
categorical kernel–cokernel pair belongs to its inherited exact structure.
The same reflection proves that E is covariantly finite in mod A.

## Failure of dualizingness and contravariant finiteness

Write D=Hom_k(-,k) and consider the contravariant functor

```text
H = D Hom_E(P_0,-).
```

It is not finitely generated. Given any G in E, choose N bounding the
indices of its indecomposable summands. For n>N,

```text
Hom_E(P_n,G)=0,             dim_k H(P_n)=n+1>0.
```

Hence no map from the representable Hom_E(-,G) onto H can be surjective.
Finite sums of representables are again represented by an object G.
Since the covariant representable Hom_E(P_0,-) is finitely presented but
its dual is not even finitely generated, E is not a dualizing k-variety.

There is also a direct approximation obstruction. Let R be the regular
simple representation k ⇉ k with maps 1 and 0. The matrices give
Hom(P_n,R)≅k for all n≥0. A putative right E-approximation G→R cannot
factor the nonzero maps P_n→R for n larger than the indices appearing in
G, because Hom(P_n,G)=0. Thus E is not contravariantly finite.

## No nonzero relative injectives

For every n≥0 there is a nonsplit exact sequence

```text
0 → P_n → P_(n+1)^2 → P_(n+2) → 0.
```

One explicit construction writes S=k[x,y], sets S_d=0 for d<0, and
represents P_n by S_(n-1) ⇉ S_n with maps multiplication by x,y.
The two maps in the sequence are (-y,x) and (x,y). Their vertexwise
exactness is the homogeneous Koszul sequence in the indicated degrees.
They are representation morphisms because multiplication commutes.
The sequence cannot split since Hom(P_(n+2),P_(n+1))=0.

All terms lie in E, so P_n is not relatively injective. Direct summands
of injectives are injective; classification then implies Inj(E)=0.
In particular E has no injective cogenerator and does not have enough
injectives. It has two indecomposable projectives and no indecomposable
injectives. This does not refute resolving PIC, since E is not
contravariantly finite.

## Canonical implications

The finite injective cogenerator in the previous coherence criterion cannot
be removed even when a finite exact projective generator remains and both
weak existence conditions are strengthened to actual kernels and cokernels.
Coherence plus a progenerator also fails to force enough injectives.
The example separates covariant from contravariant finiteness for resolving
subcategories. It is the ordinary Kronecker example, distinct from the
higher preprojective examples with split exact structures and infinitely
many relative projectives. This is an analytic counterexample; no
computation or data/ artifact was produced.
