# Two wide categories and the obstruction to products at the upper endpoint

Date: 2026-12-22T09:28:19+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional E-finite over an arbitrary field k.
Fix I=[u,s] maximal avoiding functorially finite classes in
tors A, W=s∩u^⊥ in mod A. Let t∈I and put

    w = t∩W,           ℱ_t=t^⊥ in Mod A,
    β_t = {Y∈ℱ_t : coker(Y→Z)∈ℱ_t for every map to Z∈ℱ_t}.

By [the wide category test](2026-12-22-084755-countable-generators-and-products-in-the-wide-category-of-a-torsion-pair.md), β_t[1]
consists of the objects of the large tilted heart H_t
whose every subquotient is a shift. Use β_w for the same
construction in Ind W at the restricted pair, with free
class w^⊥ there. Recall Ind W is a module category for
a finite-dimensional E-finite algebra.

Write Σ_t for the infinite simple shifts of label I at t.
Use the [operator algebras](2026-12-22-092708-intermediate-and-upper-extension-at-the-simple-corner.md)

    F=F_u ⊆ F_t ⊆ F_s=End_R(eF)ᵒᵖ,            eF_t=eF,

where K=FeF is the least nonzero ideal of F and R=eFe.
Put Δ_t=F_t/F_t e F_t. Its left modules restrict into
Ind W: as F-modules they are killed by K.

## Criteria at all points

For an **arbitrary infinite product** Y of objects of Σ_t,
including a power of a single simple, the following conditions
are equivalent.

1. Every subquotient of Y in H_t is shifted.
2. F_t∈β_t.
3. All left F_t-modules restrict into β_t.
4. All left Δ_t-modules restrict into β_w in Ind W.

Thus at u the conditions always hold. At s they hold
**exactly when no W-simple has unbounded multiplicity**,
using either small endpoint heart. Equivalently F is simple.
If some W-simple does have unbounded multiplicity, at s
even the countable power of **every** infinite simple shift
has a subquotient with nonzero ordinary cohomology in
degree zero. In this case neither eF on the left over R
nor Fe on the right over R is projective.

For b∈{t,w} we use β_b with **all** maps to the free class.
For a test on an individual monomorphism the corresponding
statement could differ.

## Reduction to a module category in W

The shifted F_t embeds in Y by [Claim 256](2026-12-22-084907-countably-generated-subobjects-of-products-modulo-the-socle.md),
giving 1⇒2. Since β_t is closed under sums and ordinary
cokernels this gives 3 by free presentations. Conversely
the bricks in Σ_t with shift removed all admit F_t-actions
by [uniform detection](2026-12-22-023544-uniform-detection-and-algebras-of-operators-on-infinite-semibricks.md).
Products are shifted ordinary products, proving 3⇒1.

Inside Ind W the t-free and w-free tests agree: a finite
image from t belongs to t∩u^⊥, hence to w. The inclusion
is exact with ordinary cokernels. This gives 3⇒4.

Assume 4 and put L=F_t. For every L-module M let

    M₀ = {m∈M : eF m=0},                M₁=M/M₀.

This is an L-submodule since eL=eF. It is the largest
Δ_t-submodule. The quotient embeds into Hom_R(eF,eM),
so has no nonzero submodule killed by K. It is thus s-free:
finite images from s in an F-module are F-stable in W by
the [ring theorem](2026-12-22-091138-one-infinite-brick-determines-a-ring-epimorphism-and-two-semibricks.md). By 4 we get M∈ℱ_t.
This holds for **all** L-modules. Restriction from L is
therefore fully faithful since L/im A∈Gen t, by the
ordinary defect calculation, so A→L is a ring epimorphism.

We claim that for every X∈w,

    Ext¹_A(X,M₁) = 0.                                          (1)

Indeed on L-modules the functor Ext¹_A(X,−) is represented
by a finitely presented left L-module V_X. Tensor an ordinary
finite-projective-term resolution of X with L. Its last
differential onto degree zero is epic, since L⊗_A X=0 by
testing against D(L_L)∈ℱ_t. Split off the resulting
contractible part. The degree-one homology V_X now represents
the functor by adjunction, and has a finite presentation.

The R-module eV_X is finitely generated since eL=eF is so
over R. For **every** simple left R-module S we have

    Hom_R(eV_X,S)
       ≅ Hom_L(V_X,Hom_R(eL,S))
       ≅ Ext¹_A(X,G_s(S)) = 0,

by the [upper extension formula](2026-12-22-092708-intermediate-and-upper-extension-at-the-simple-corner.md) on simples
and the vanishing from W at s. Thus eV_X=0 by the existence
of simple quotients for nonzero finitely generated modules.
So V_X is a Δ_t-module, proving (1).

To prove M∈β_t it suffices now to test embeddings for
**all** L-modules. The kernel of any map to a member of
ℱ_t is L-stable by L/im A∈Gen t, so its ordinary image is
again an L-module. Suppose M⊆Z∈ℱ_t. The quotient is
u-free since F-modules belong to β_u. If it contains a
nonzero finite member X of t, then X∈w. The preimage is
an extension of X by M with middle term t-free. By (1)
it is pushed out from an extension by M₀. The latter
extension embeds in the pushout, so is itself t-free.
Its terms belong to Ind W by extension closure. But M₀
belongs to β_w by 4, so the cokernel X must be w-free.
This contradiction proves 3.

## Why a finite simple forces failure at s

The algebra Δ_s is zero iff K=F. The reverse implication
is clear since then 1∈FeF. For the other implication, by
the endomorphism ring formula, Δ_s=0 means the identity
of the left R-module eF factors through a finite sum of
copies of R: e acts by the projection onto eFe. This
is equivalent to projectivity of eF, since eF is finitely
generated. Consider the map

    Fe → Hom_R(eF,R),             v ↦ (w↦wv).

It is injective by the absence of nonzero finite-dimensional
left ideals of F. Its source is finitely generated over R on
the right and the target, under projectivity of eF, is
finitely generated projective. Its cokernel is therefore
finitely presented and has no maps to R. Indeed any such
map comes by evaluation at some w∈eF, and wFe=0 implies
wK=0, hence w=0 by the absence of nonzero finite-dimensional
right ideals. By the [finite presentation theorem](2026-12-22-092157-the-two-kernels-of-a-finite-presentation-over-an-operator-algebra.md)
the cokernel vanishes. Thus F_s e=Fe. Since eF_s=eF we
obtain 1∈F_s e F_s=FeF=K. Apply the opposite argument also.

At s we have w=W, so β_w=0. This proves the endpoint test
by 4 and the [visibility theorem](2026-12-22-091445-the-finite-simple-modules-visible-from-one-infinite-brick.md). More
generally the kernel of

    F/K → Δ_t

lies in the Jacobson radical of F/K. To see this, any
idempotent p∈F∩F_s e F_s makes eFp a finitely generated
projective over R by the same factorization argument applied
to the projection given by p. The same dual proof with pFe
gives pFe=Hom_R(eFp,R). Express the identity of eFp using
finitely many functionals and generators. It follows that
right multiplication by p on eF is given by right multiplication
by a sum of products from pFe and eFp. The action is faithful,
so p∈K. If the kernel for t were outside the radical, the
finite-dimensional algebra F/K would give a nonnilpotent
element in that kernel. Lift it in F∩F_t e F_t and take
the nonzero-part idempotent polynomial of the lift, possible
by local finite dimensionality. This idempotent is still
nonzero modulo K, impossible.
