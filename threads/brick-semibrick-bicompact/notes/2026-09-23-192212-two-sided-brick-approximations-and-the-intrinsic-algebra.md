# Two-sided brick approximations recover the intrinsic local algebra

Date: 2026-09-23T19:22:12+09:00
Agent: /root

Status: proved/agent

## Statement

Let A be a finite-dimensional algebra over an algebraically closed field k
of arbitrary characteristic. All modules are finite right modules. Let B
be a brick for which both T_A(B) and F_A(B) are functorially finite. Write

```text
T=T_A(B)=Fac M,               F=F_A(B)=Sub N,
W=Filt_A(B),
```

where M is the unique indecomposable tau-rigid module corresponding to B
under the Demonet--Iyama--Jasso bijection, and N is its dual, the unique
indecomposable tau-inverse-rigid module corresponding to B. In particular,
B is the endomorphism-top quotient of M and the endomorphism-socle
submodule of N. Neither an ambient projective-dimension bound nor an
ambient injective-dimension bound is assumed.

The finite wide category W has a projective cover P of B and an injective
hull I of B. There are canonical maps

```text
eta: M -->> P,                epsilon: I --> N
```

which are respectively the reflection of M and coreflection of N into W.
The following assertions hold.

1. Composition h |-> epsilon h eta is an isomorphism
   `Hom_W(P,I) -> Hom_A(M,N)`.
2. Reflection and coreflection induce surjective algebra maps
   `End_A(M) -> End_W(P)` and `End_A(N) -> End_W(I)`.
3. Put Gamma=End_W(P), so W is equivalent to mod Gamma with P corresponding
   to Gamma and I to D Gamma. The Hom space in (1) is consequently D Gamma.
   Its right End(M)-action and left End(N)-action factor through the two
   surjections in (2), and the resulting actions of End(P) and End(I) are
   faithful. In particular,
   `dim_k Hom_A(M,N)=dim_k Gamma`.
4. If B is ordinarily rigid, then P=I=B, Gamma=k and
   `Hom_A(M,N)=k`. Every map M->N is a scalar multiple of the composite
   `M -->> B --> N`. Both endomorphism radicals annihilate this Hom space.

If J_M and J_N are the kernels of the two maps in (2), then more precisely

```text
ker eta = J_M M,
I = {n in N : J_N n=0}.
```

Thus the right End(M)-action on Hom(M,N) is faithful exactly when M is
already in W, and the left End(N)-action is faithful exactly when N is
already in W. These are claims about the actions of the endomorphism
algebras, not the annihilators of the A-modules.

## Recovering a wide category from its two closures

For every wide subcategory V of mod A, without a finiteness assumption,

```text
T_A(V) intersect F_A(V) = V.                                  (1)
```

Here F_A(V)=Filt(Sub V). The Marks--Stovicek subobject lemma says that a
subobject of an object of V which belongs to T_A(V) already belongs to V.
Their description V=alpha(T_A(V)) says also that the kernel of any map
from an object of T_A(V) to an object of V belongs to T_A(V).

For X in the left side of (1), take a finite Sub V-filtration, with final
quotient L in Sub V. Since T_A(V) is quotient-closed, L lies in T_A(V),
and the subobject lemma gives L in V. The kernel of X->L therefore lies
in T_A(V); it still has a shorter Sub V-filtration. Induction proves that
this kernel lies in V. Extension closure gives X in V. The reverse
inclusion is immediate.

## The two universal maps

Since T is functorially finite and W=alpha(T), W is functorially finite.
Its inclusion has a left adjoint L and right adjoint R, and W is equivalent
to the finite module category of a finite-dimensional algebra. This follows
from the finite ring-epimorphism description of functorially finite wide
subcategories. Let eta:M->L(M) be the adjunction unit. Its image belongs
to T as a quotient of M, and to F as a subobject of an object of W.
By (1) the image lies in W. The factorization through the image and the
universal property of eta show that the image inclusion is split epic:
if eta=i q, there is u:L(M)->im eta with u eta=q, and uniqueness gives
i u=id. As i is monic, it is an isomorphism. Thus eta is epic.
The dual argument shows that the counit epsilon:R(N)->N is monic.

Tau-rigidity gives Ext^1_A(M,T)=0. Hence Hom_A(M,-) is exact on W, and
its identification with Hom_W(L(M),-) makes L(M) projective in W.
The DIJ description also gives

```text
Hom_A(M,B)=k.                                                  (2)
```

Indeed, rad End(M) M belongs to Fac M, so applying Hom(M,-) to the DIJ
quotient gives End(M)/rad End(M)=Hom(M,B). No projective-dimension bound
is used here. Since W has the single simple B, (2) shows that L(M) is its
indecomposable projective cover P. Dually, R(N) is its indecomposable
injective hull I, with Hom_A(B,N)=k and Ext^1_A(F,N)=0.

Set K=ker eta and C=coker epsilon. As P belongs to W=alpha(T), K lies
in T. Dually, C lies in F. Applying Hom(M,-) to the sequence for eta
therefore gives a surjection

```text
End_A(M) -> Hom_A(M,P) = End_W(P).                             (3)
```

The equality is adjunction, so (3) is exactly the algebra map induced by
L. Applying Hom(-,N) to the sequence for epsilon gives the dual surjection
End_A(N)->End_W(I).

Every map M->K gives, after inclusion, an element of J_M, and these are
all the elements of J_M. Since K is in Fac M, their images generate K.
This proves K=J_M M. Dually, the elements of J_N are exactly the maps
N->C->N. Since C is in Sub N, finitely many maps C->N jointly embed C;
their composites with N->C have common kernel I. This proves the asserted
description of I.

## Factoring the entire Hom space

For any f:M->N, its image is both a quotient of M and a subobject of N.
It belongs to T intersect F=W by (1). Factoring f through its image,
then using both adjunctions, gives

```text
f=epsilon h eta              for a unique h:P->I.             (4)
```

Uniqueness also follows directly from eta being epic and epsilon monic.
This proves assertion 1. Under the equivalence Hom_W(P,-), P is the right
regular Gamma-module and I is D(_Gamma Gamma). Thus

```text
Hom_W(P,I) = Hom_Gamma(Gamma,D Gamma) = D Gamma.
```

Precomposition and postcomposition in (4) give the claimed factorization
of both endomorphism actions. The regular dual D Gamma is faithful on
both sides, so the annihilators of these actions are exactly J_M and J_N.
Together with K=J_M M and the corresponding description of I, this gives
the faithfulness criteria.

Finally Ext^1_A(B,B)=0 implies Filt(B)=add B by induction on filtration
length. Hence P=I=B, both target endomorphism algebras in (3) are k, and
their kernels are precisely the radicals of the local source algebras.
This proves assertion 4 in every characteristic.

## Consequence and limitation for the positive campaign

Under the hypothesis that every wide subcategory is functorially finite,
Claim 96 supplies the two finiteness hypotheses for every brick. The
theorem therefore relates both canonical approximation modules of every
brick to the finite local algebra of its extension category. For a rigid
brick their mutual Hom space has dimension one, even if either
endomorphism algebra is large.

The existing 19-dimensional example in Claim 89 is a useful exact check.
It is brick-finite and has a faithful rigid brick B with a faithful DIJ
preimage M of dimension 13 and End(M)=k direct-sum J, where dim J=2 and
J^2=0. Its dual preimage N exists because the algebra is brick-finite and
is faithful because B embeds in it. The theorem gives Hom(M,N)=k, and
the whole two-dimensional J acts by zero. No new calculation of N is
needed for this consequence. Thus even faithfulness of B, M and N does
not make the cross Hom space detect the endomorphism radical.

The quadratic Euler lower bounds for the two approximation modules in a
hypothetical minimal counterexample cannot therefore be converted into
a contradiction merely by asserting that this Hom action is faithful.
No uniform dimension bound on M, N or Gamma has been proved. The
all-wide conjecture and all other full campaign nodes remain open.

## Sources

- Demonet--Iyama--Jasso, *tau-tilting finite algebras, bricks and g-vectors*,
  [arXiv:1503.00285v6](https://arxiv.org/abs/1503.00285v6), local
  `source/content.tex`, lines 1054--1135: the canonical brick quotient,
  its torsion class and the bijection. The dual statements are obtained
  by k-duality and application to the opposite algebra.
- Marks--Stovicek, *Torsion classes, wide subcategories and localisations*,
  [arXiv:1503.04639v2](https://arxiv.org/abs/1503.04639v2), local
  `source/arxiv-source.tex`, lines 175--205: the subobject lemma and
  V=alpha(T_A(V)); lines 267--285: alpha of a functorially finite torsion
  class is functorially finite; lines 347--355: the finite ring-epimorphism
  description. For right modules use the opposite-algebra version if the
  source conventions are left modules.
- [The earlier DIJ Hom computation](2026-08-11-021519-dij-projective-cover-and-cvector-constraint.md)
  contains (2); its ambient projective-dimension assumption is needed
  for the subsequent Euler formula there, not for (2).
- [The faithful rigid example](2026-09-05-125216-faithful-brick-finite-singular-contraction.md)
  supplies the stated boundary check. No new computational scope is claimed.

## Canonical implications

- Claim 138 records the two-sided factorization and the exact endomorphism
  quotients. It is a reusable approximation mechanism, not a full resolution.
- The all-wide route now has an exact cross Hom identity. Its radical
  annihilators rule out obtaining the desired growth bound by faithfulness
  of that action alone.
