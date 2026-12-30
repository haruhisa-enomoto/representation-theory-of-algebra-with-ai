# Liftable framings force strict pairs

Date: 2026-09-11T20:01:12+09:00
Agent: /root
Status: proved/agent; partial progress on allocation 48

## Scope

Let k be algebraically closed, B finite-dimensional, E a finite-dimensional
right B-module, and Λ=B[E]. Use Wang's triples M=(N,W,η), with
η:W→Hom_B(E,N), and write l=dim W. A mixed brick has N,W nonzero
and End_Λ(M)=k. Its pair is strict when

```text
dim End_B(N)−1 < l(dim Hom_B(E,N)−l),
```

and critical when equality holds. The source is Qi Wang, *On bricks of
one-point extension algebras*, arXiv:2608.00395v1, locally
`references/items/arxiv/2608.00395v1/source/3._main-arxiv-v1.tex`:
scalar stabilizers at lines 502–552, admissibility at line 645, uniqueness
of a critical brick for a fixed pair at lines 770–786, and the target
at lines 1299–1301. The previous
[projective-framing proof](2026-09-11-194849-projective-framings-and-degenerations-in-wangs-question.md)
is retained as the first version of this argument.

No projectivity of E is assumed below unless stated. The full Wang
conjecture remains the campaign target. The results supply necessary
conditions and do not resolve that conjecture.

## An extension test without projectivity

Let M be a mixed brick with a decomposition N=X⊕Y. Regard its framing
as a B-map W⊗_k E→N, and denote its component into X by η_X.
Suppose that a nonzero class ξ∈Ext^1_B(X,Y) satisfies

```text
η_X^*(ξ)=0 in Ext^1_B(W⊗_k E,Y).
```

If Z is the middle term of ξ, then Λ has a realized strict pair with
old part Z and new dimension l.

Here X and Y need not be indecomposable or distinct. In particular,
if Λ has no realized strict pair, then for every such decomposition
of the old part of every mixed brick the linear map

```text
Ext^1_B(X,Y) → Ext^1_B(W⊗_k E,Y),    ξ ↦ η_X^*(ξ)
```

is injective.

### Proof

Choose a k-linear splitting of 0→Y→Z→X→0. Its B-action has diagonal
blocks given by X and Y and an off-diagonal cocycle c. Replacing c
by t c gives an algebraic family Z_t with Z_0=Y⊕X and Z_t≅Z for
t≠0. Pullback vanishing means that η_X lifts to a B-map into Z.
Write a chosen lift, in the splitting, as (β,η_X). If η_Y is the
other component of the original framing, set

```text
η_t = (η_Y+tβ, η_X) : W⊗E → Z_t.
```

The cocycle equations show directly that this is B-linear for every t.
At t=0 it is the original framing, with the two summands reordered.
Consequently M_t=(Z_t,W,η_t) is a family through M. Since the brick
locus is open, M_t is a mixed brick for t in a nonempty open subset
containing zero. In particular this holds for a dense open subset
of nonzero parameters.

All those nonzero fibers have old part isomorphic to Z and new
dimension l. Suppose that this pair were critical. Critical-pair
uniqueness would make all these brick fibers isomorphic to one M'.
It would follow that M lies in the closure of the orbit of M'.
But both are bricks of the same dimension vector. Their orbits under
the same product of general linear groups therefore have the same
dimension, namely the group dimension minus one. A distinct orbit in
an orbit closure has strictly smaller dimension. Thus M≅M'.

This is impossible because Z is not isomorphic to X⊕Y. To check this
last assertion without any indecomposability assumption, apply
Hom_B(X,−) to the extension. If Z≅Y⊕X, dimension comparison would
make Hom_B(X,Z)→End_B(X) surjective. A lift of the identity splits
the extension, contradicting ξ≠0. Hence the realized pair for Z is
strict, as claimed.

## Degenerations on which Hom dimension is constant

The projective-framing degeneration test also has the following version
for arbitrary E. Suppose N is a proper degeneration of N', is the old
part of a mixed brick, and

```text
dim Hom_B(E,N') = dim Hom_B(E,N).
```

Then N' is the old part of a realized strict pair with the same l.

Indeed, on the reduced orbit closure of N', the equations defining
Hom_B(E,−) form a matrix of regular functions. The locus where its
kernel has the displayed common dimension is open and contains N
and the orbit of N'. On this locus the kernels form a vector bundle:
one may invert a maximal nonzero minor and solve for the corresponding
coordinates. The spaces of l-framings form its l-fold direct sum.
Every framing at N therefore lies in the closure of framings over
the orbit of N'. Openness of the brick locus supplies a mixed brick
over N'. Proper degeneration strictly lowers End dimension, while
the assumed Hom dimension stays constant. The strict inequality
follows. When E is projective, its Hom dimension depends only on the
dimension vector, recovering the previous degeneration theorem.

## Relative extension consequences

Define F_E(X,Y)⊂Ext^1_B(X,Y) to consist of classes whose pullback
along every map E→X vanishes. Equivalently, the corresponding short
exact sequence remains exact after applying Hom_B(E,−). This is a
k-vector subspace, additive in both variables.

Assume there is no realized strict pair. The extension test implies

```text
F_E(X_i,X_j)=0
```

for distinct indecomposable types occurring in the same old part.
If a type X_i occurs at least twice, then F_E(X_i,X_i)=0 as well:
use one copy as Y and the other as X, including remaining summands
in X and taking the extension class zero on them. Pullbacks of a
class in F_E vanish on every framing component, so the test applies.

Under E-visible finiteness, list the visible indecomposables as
X_1,...,X_t. All old summands of a mixed brick are visible. Thus
for every such old part N,

```text
dim F_E(N,N) ≤ Σ_i dim F_E(X_i,X_i).
```

Only types with F_E(X_i,X_i)=0 can occur with unbounded multiplicities.
For projective E, F_E is ordinary Ext^1, so this recovers the earlier
multiplicity and ordinary self-extension restrictions.

For clarity, ordinary self-extensions of a critical mixed brick need
not equal F_E(N,N). For arbitrary E, the extension-of-triples argument
gives the exact sequence

```text
0 → End_Λ(M) → End_B(N)⊕End_k(W) → Hom_B(W⊗E,N)
  → Ext^1_Λ(M,M) → Ext^1_B(N,N) → Ext^1_B(W⊗E,N),
```

where the last map pulls back along η. Criticality makes the middle
cokernel zero, so restriction identifies Ext^1_Λ(M,M) with
ker(η^*) in Ext^1_B(N,N). This kernel contains F_E(N,N), but need
not be identified with it by the argument. The bound just proved is
only a bound on the latter subspace. If E is projective, the last
Ext space vanishes and the ordinary bound in the previous note follows.

## A nonliftable degeneration over a brick-finite algebra

The condition on the framing cannot simply be discarded. Let
B=k(1→2), let S_1,S_2 be its simples, let P be its indecomposable
module of dimension (1,1) with arrow equal to one, and put
E=S_1⊕S_2. Then Λ has the presentation

```text
0 --a--> 1 --b--> 2,       0 --c--> 2,       ab=0.
```

It has dimension six. B has precisely the indecomposables S_1,S_2,P,
so it is brick-finite and E-visible finite. Take M with dimension
(1,1,1), a=c=1 and b=0. This is a brick. Its old part N=S_1⊕S_2
has r=h=2 and l=1, so its pair is critical. The old part N is a
proper degeneration of P, but h(P)=1, whereas h(N)=2.

There is no lift of this framing along the standard degeneration
b=t: the relation a b=0 forces a=0 for t≠0, inconsistent with
the special value a=1. In extension terms, the nonsplit class in
Ext^1_B(S_1,S_2) remains nonzero after pullback along the projection
E→S_1, which has a section.

In fact Λ has exactly eight bricks, and no strict pair. Here is a
direct completeness check using the three old indecomposable types.
An old part cannot contain both P and S_1: the nonzero map P→S_1
annihilates every map E→P, and its corresponding off-diagonal
endomorphism of the old part kills every framing. Such a triple
cannot be a brick.

Thus the old part has one of the forms

```text
S_1^u⊕S_2^v,       P^w⊕S_2^v.
```

For the first, h=u+v and r=u²+v². Admissibility implies
3u²−2uv+3v²≤4, leaving only (u,v)=(1,0),(0,1),(1,1).
For the second, h=w+v and r=w²+v²+wv. It implies
3w²+2wv+3v²≤4, leaving only (w,v)=(1,0),(0,1).
In every case l=1. After the duplicate S_2 is removed, these give
four mixed pairs, all critical. Each is realized: use the unique
nonzero framing for S_1,S_2,P, and both nonzero components for
S_1⊕S_2. Critical-pair uniqueness gives exactly four mixed bricks.
Together with the three old bricks and the new simple there are eight.

This proves that an old-module degeneration alone does not force a
strict pair for nonprojective E, even with both finiteness hypotheses
in Wang's conjecture. It is an obstruction to the attempted proof,
not a counterexample to the conjecture.

## Canonical implications and remaining gap

Strengthen Claim 46 with the framing-compatible extension test and
the constant-Hom degeneration test, retaining its projective corollaries.
No new numbered claim, allocation or resolution is needed. Arbitrary E
is now covered by the extension test, but the lifting condition is
substantive. The six-dimensional example prevents deleting that condition.
Neither the relative extension bounds nor the injective pullback maps
bound all realized critical pairs. That finiteness gap, and Wang's full
conjecture, remain open. The free goal stays active with every exclusion
unchanged. No computation or data artifact was produced.
