# Kernel Ext detectors and the finite-test gap

Date: 2026-09-11T22:07:31+09:00
Agent: /root

Evidence: proved/agent. This is a limitation of a proposed proof route,
not a counterexample or resolution of AUS-036.

Let A be a finite-dimensional algebra over any field and C⊆mod A
be full, additive, summand-closed, extension-closed and functorially
finite. Write P=P(C). Use the finite ordinary generator G∈P and
cogenerator Q∈P constructed in the
[fixed-radical note](2026-09-11-215620-relative-projectives-and-a-fixed-infinite-radical.md).
That note also constructs right almost split morphisms inside P.
All radicals below are internal to P.

**Lemma.** For every indecomposable X∈P which is not a summand
of G, choose a right almost split map u_X:E_X→X in P. Then u_X
is epic, its kernel K_X lies outside C, and there is a natural
isomorphism of functors on P

```
Ext¹_A(-,K_X)|_P ≅ Hom_A(-,X)|_P / rad_P(-,X).
```

In particular Ext¹_A(X,K_X)≠0. If X is a summand of neither G
nor Q, then Ext¹_A(G⊕Q,K_X)=0. Distinct indecomposable choices
of X yield nonisomorphic kernels K_X.

**Proof.** There is an ordinary epimorphism G^r→X. It cannot
split, since otherwise X would be a summand of G. It therefore
factors through u_X, proving that u_X is epic. Its kernel cannot
lie in C, since Ext¹_A(X,C)=0 would then split u_X.

Apply Hom_A(P',-) to 0→K_X→E_X→X→0, for P'∈P. Since
E_X∈P⊆C, the group Ext¹_A(P',E_X) vanishes. The resulting
cokernel description is

```
Ext¹_A(P',K_X) ≅ coker[Hom_A(P',E_X) → Hom_A(P',X)].
```

The image is rad_P(P',X). Indeed, because X is indecomposable,
the radical maps P'→X are exactly the nonretractions. They all
factor through u_X by its defining property, and every map
factoring through u_X is a nonretraction. This proves the natural
isomorphism.

At P'=X its value is End_A(X)/rad End_A(X), a nonzero division
algebra. At an indecomposable P' not isomorphic to X it is zero.
The assertions for G⊕Q and nonisomorphic kernels follow: two
isomorphic kernels would give isomorphic Ext functors, whereas
the corresponding quotients have different indecomposable supports. ∎

No minimality or indecomposability of K_X is needed here. The right
almost split maps used in this proof belong to P, not necessarily
to C; those two morphism classes should not be identified.

If P were infinite, the lemma would give infinitely many different
kernels K_X outside C which are invisible to Ext¹_A(G⊕Q,-),
while each is detected by its own X. This conditional conclusion
does not assert the existence of an infinite P.

The proposed general proof cannot infer Ext¹_A(P,K_X)=0 merely
from relative projectivity or from vanishing against the finite
ordinary generator and cogenerator. Relative projectivity tests
second arguments in C, and these kernels are outside C. The
displayed formula shows the actual missing groups explicitly.
Any successful use of these kernels must exploit additional
relations among their approximations or between these groups;
their direct vanishing is unavailable.

The fixed-infinite-radical criterion and the field-extension results
remain valid. No general radical vanishing, full resolution,
numerical computation, or new data output is obtained here.
