# Second-Serre maps and the degree-zero discriminator

Date: 2026-10-10T01:07:00+09:00
Agent: /root/regular_ext_construction; record assembled by /root
Status: proved/agent, not independently audited or owner-checked.
No new QPA computation or endomorphism-algebra allocation.

## Result and remaining map spaces

Let P be the smooth proper Liu--Shen phantom, with Serre functor S.
Enhanced natural transformations satisfy

```text
Nat^d(Id_P,S^2) = D HH^(-d)(P).                    (1)
```

In particular there is a unique degree-zero class up to scalar, dual
to1 in HH^0(P)=k. It is nonzero as an enhanced natural transformation
but its component on EVERY compact object is zero in P. Its cone is
conservative and is not an equivalence; neither actual eventual
counit nor actual eventual unit can hold for that cone.

The shifted maps with d<0 are not excluded by this argument. The
literature gives dimensions243,330,140 at d=-3,-4,-5, respectively.
There are also the spaces dual to HH^1(P) and HH^2(P), without any
new dimension assertion here. We give an explicit finite ambient
bimodule formula for all these spaces and their evaluations.

This is a finite discriminator for the first proposed noncentral map,
not a GSC refutation and not an exclusion of all second-Serre cones.

## 1. Serre duality in the category of kernels

Choose any smooth proper dg algebra E presenting P, for example the
finite three-object matrix model constructed in
[the finite whole-phantom model](2026-10-10-003459-finite-projective-model-of-the-whole-phantom.md). Write Delta=E for its diagonal
and D_E=DE for the invertible bimodule of the Serre functor.
The kernel category C=Perf(E^e) is smooth proper, and its Serre functor
on a bimodule M is

```text
S_C(M)=D_E tensor_E^L M tensor_E^L D_E.
```

This follows from D(E^e)=DE tensor_k D(E^op) and the usual Serre functor
on perfect modules. In particular

```text
S_C(Delta)=D_E tensor_E^L D_E,
```

the kernel of S^2 on P. Serre duality in C gives

```text
RHom_C(Delta,S_C Delta) = D RHom_C(Delta,Delta).
```

Taking degree d gives(1), including its sign. No inference from the
vanishing of consecutive-Serre map spaces is used in this calculation.
The cohomological dimensions used above are the inherited Liu--Shen
arXiv:2609.27191v1 values, local `draft5.tex` lines1082--1110. This note
does not independently audit that source computation.

## 2. A general zero-component lemma

Suppose more generally that P is a nonzero smooth proper idempotent-
complete k-linear category with K0(P)=0 and HH^0(P)=k. Let

```text
eta: Delta -> S_C Delta
```

be the nonzero morphism corresponding under Serre duality to the
functional End(Delta)=k -> k that sends1 to1. Then eta_X=0 for every
X in P.

First record the elementary almost-vanishing property, with its proof.
If g:S_C Delta->M and g eta is nonzero, Serre duality supplies
h:M->S_C Delta such that the Serre trace of h g eta is nonzero.
But h g belongs to End(S_C Delta)=k, so h g is a nonzero scalar
multiple of the identity. Thus g is a split monomorphism. In particular,
postcomposition by every non-section kills eta.

Now let T_X:C->P be evaluation on X, so T_X(M)=M tensor_E^L X.
Its right adjoint is the finite rank-one kernel

```text
R_X(Y)=Y tensor_k DX.
```

Smooth properness ensures these are functors on perfect objects. Let
g be the adjunction unit on S_C Delta. Under the adjunction,
g eta corresponds exactly to the component

```text
eta_X:X -> S^2 X.
```

If eta_X were nonzero, the preceding property would make g a split
monomorphism. Apply S_C^(-1) to this splitting. The result is that the
identity kernel Delta is a retract of the rank-one functor

```text
Z |-> S X tensor_k RHom_P(X,Z).                   (2)
```

To check the Serre placement without any bimodule-side ambiguity, write
R(A,B) for the functor B tensor RHom(A,-). Its kernel is
B tensor D(S A), and

```text
S_C R(A,B)=R(S^(-1)A,S B).
```

The evaluation right adjoint R_X(S^2X) is R(S^(-1)X,S^2X).
Applying S_C^(-1) gives R(X,SX), exactly(2).

## 3. Why that retraction contradicts the phantom Euler form

We prove the needed assertion about(2) rather than assume an
objectwise-splitting or Hochschild-trace principle.

If the identity functor is a retract of(2), every object Z is a retract
of a finite direct sum of shifts of SX, since RHom(X,Z) is a finite
vector-space complex. Thus SX generates P. Set G=X direct_sum SX,
also a generator, and let B=RHom_P(G,G). Under dg Morita equivalence
the identity kernel becomes the diagonal B, while(2) becomes an
external tensor product of two representable summands of the regular
B-modules: both X and SX are actual summands of G.

Taking cohomology of the retraction gives a retraction of the finite
graded algebra H=H^*(B), as an H-bimodule, from an external tensor
product of two projective representable H-modules. Tensoring over k
commutes with cohomology here. That external product is a direct
summand of a free H-bimodule. Hence the diagonal H is projective over
H^e: H is a separable finite-dimensional graded algebra. Forgetting
the grading in the degree-zero splitting shows that the underlying
finite algebra is separable, hence semisimple.

A finite-dimensional Z-graded semisimple algebra has a graded simple
projective module whose graded endomorphism division algebra is
concentrated in degree0. One direct reason for the last assertion is
that a nonzero invertible homogeneous element of degree n!=0 would
have nonzero powers in unbounded degrees, impossible in finite total
dimension. Choose the corresponding homogeneous primitive idempotent
in H^0. It splits the object G in P. The resulting nonzero summand Y
has self-Hom concentrated in degree0, with a finite-dimensional division
algebra as End(Y). Consequently

```text
chi(Y,Y)=dim_k End(Y)>0.
```

On the other hand the Euler form factors through K0(P), which is zero.
This contradiction excludes the retraction(2), and proves eta_X=0
for every X. The argument uses K0(P)=0; it makes no unsupported claim
that every enhanced map in(1) is detected by its object components.

## 4. Consequence for the actual degree-zero cone

Put Q=Cone(eta:Id->S^2). Although eta need not vanish as an enhanced
map, each object satisfies

```text
Q(X) is isomorphic to S^2 X direct_sum X[1].       (3)
```

No natural splitting of the functor is asserted. Equation(3) suffices
to make Q conservative. It is not an equivalence: choose a nonzero
indecomposable object X in this Hom-finite idempotent-complete category;
its image in(3) is a sum of two nonzero objects. An equivalence would
preserve indecomposability.

For any conservative endofunctor with right adjoint, an eventual
counit forces the counit itself to be invertible. The triangle identity
then makes the unit invertible after applying the conservative functor,
and hence invertible itself. Such a functor is an equivalence. Applying
this observation to Q excludes every eventual-counit exponent.

Its actual right adjoint is

```text
Q^R = Cone(S^(-2) --eta S^(-2)--> Id)[-1].
```

The displayed mate also has zero components. Therefore Q^R is likewise
conservative and non-equivalent, and the opposite eventual-unit test
fails as well. This conclusion is about the actual adjunction; it is
not based on replacing eta by zero as a bimodule map.

## 5. A finite ambient A25 formula for every shifted map

Return to D=Perf(A25), with j:P->D, r=j^R and right projector Pi=j r.
Let J be its perfect A-bimodule kernel and let D_A=DA. The existing
three right-mutation cones against SE,SF,SG give J explicitly. Their
actual seed complexes are in `data/gorenstein-symmetry-counterexample/liu_shen_phantom_seed_maps.json`.

Choose bimodules H for j and U for r. Then U tensor_A H=E and
J=H tensor_E U. The fully faithful embedding of kernel categories is

```text
I(M)=H tensor_E M tensor_E U,
I^R(N)=U tensor_A N tensor_A H.
```

The second H here is the right-A dual of U. It is not the kernel of
r^R; confusing these two duals would give the wrong Serre placement.
Its full faithfulness follows from U H=E. The diagonal maps to J.
The Serre kernel of P is U D_A H. Thus I sends S^2 to

```text
J tensor_A D_A tensor_A J tensor_A D_A tensor_A J.
```

Adjunction equivalently gives the smaller formula

```text
RHom_(E^e)(Delta,S^2-kernel)
  = RHom_(A^e)(J, D_A tensor_A^L J tensor_A^L D_A).
                                                               (4)
```

The right side is D RHom_(A^e)(J,J) by ambient bimodule Serre duality,
consistent with(1). Both the morphism and its evaluation on an object
are therefore obtainable using the finite A25 presentation, the fixed
mutation kernels, and ordinary bounded derived tensor/Hom operations.
There is no need to expand End(K).

For a concrete object X in P, evaluation means tensoring the chosen
map in the fully projected version of(4) with jX, then applying r.
To use a cohomology class from(4), one must retain a cycle representative
and this evaluation map; the vector-space dimension alone does not
decide whether its component is an isomorphism.

For example both HH^5(P) and Ext^5(rE,rE) have dimension140, and both
involve the length-two E->F->G contribution in the source. No
identification of the characteristic map between these two spaces is
claimed. Computing that actual map is a finite possible next test for
the shifted d=-5 class, not a consequence of equal dimensions.

## 6. Actual cone-counit matrix for a shifted candidate

Let V=S^2[d] and let alpha:Id->V be any closed enhanced map furnished
by(4). Denote its actual right mate by alpha^R:V^R->Id. For
Q=Cone(alpha), the cone of its actual counit Q Q^R->Id is represented
by the following three outer layers, with their internal differentials:

```text
outer degree -2: V^R
outer degree -1: (V tensor V^R) direct_sum Id
outer degree  0: Id direct_sum V.

d_(-2) = (alpha tensor Id, alpha^R),

d_(-1) = [ evaluation_V,       -Id    ]
          [ V tensor alpha^R,  -alpha ].
```

An inessential simultaneous sign change in the degree-2 layer accounts
for alternate cone conventions. The evaluation and mate are the actual
ones. The two squares vanish by adjunction and naturality. The finite
matrix formula thus specifies precisely the complex whose Q-powers
must vanish. It does not replace evaluation_V by an arbitrary objectwise
isomorphism, or assume that alpha commutes with V.

For d=0 the preceding argument decides the test negatively without
expanding this matrix. For the negative shifts the maps and this
intrinsic counit test remain open.

The [projected-seed calculation](2026-10-10-010700-projected-seed-has-no-shifted-second-serre-period.md) further shows that the fixed object X=rE has no shifted second-Serre period. It does not exclude periodicity of other objects.
