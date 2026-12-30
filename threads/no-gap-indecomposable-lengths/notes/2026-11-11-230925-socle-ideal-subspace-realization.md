# Socle-ideal realization by subspaces over a finite quotient

Date: 2026-11-11T23:09:25+09:00
Agent: Codex, constructing agent
Status: proved/agent; not independently audited or owner-checked. No novelty claim.

## Scope

Let A be a finite-dimensional split basic k-algebra, J its radical, and
I=ku a one-dimensional two-sided ideal with JI=IJ=0 and I⊂J. Write
u=euf for primitive idempotents, put B=A/I, and let S be the simple at e.
Modules are finite-dimensional left modules. The construction works over
every field k under these splitness assumptions.

We give a full description of mod A by subspaces in a functor on mod B.
If B is representation-finite, this is a matrix problem on finitely many
indecomposable objects. Its additional length is a vector-space codimension,
and enlargement of the subspace is quotienting by copies of S. This differs
from the [finite torsion-half description](../../multiplicative-basis-conceptual-proof/notes/2026-09-09-105135-finite-torsion-halves-and-canonical-extension-gluing.md):
the canonical kernel is IM, so it is semisimple of one simple type.

This is a reduction, not a proof of no-gap. Indecomposability of the
subspaces of consecutive codimensions remains the essential question.

## 1. Two finite-dimensional functors

For Q∈mod B define

    E(Q)=Ext¹_A(Q,S),       F(Q)=E(Q)*,
    V(Q)=f(Q/JQ).

Here * is k-duality. F and V are additive covariant functors on mod B.
For an extension ξ:0→S→M→Q→0, multiplication by u induces a functional
V(Q)→k: lift q∈fQ to M, apply u, and use S_e=k. This is well-defined
since I annihilates S and JI=IJ=0. It is linear in ξ by the sum and
pushout description of addition in Ext. Thus there is a natural map

    ρ_Q:E(Q)→V(Q)*.

Put H(Q)=im(ρ_Q*:V(Q)→F(Q)). Naturality makes H a subfunctor of F.
Surjectivity of ρ_Q is not assumed. In particular no change-of-rings
obstruction in Ext² is discarded.

For a vector space W, identify T=S⊗_k W. An extension of Q by T corresponds
to a linear map

    q_ξ:F(Q)→W

through Ext¹_A(Q,S⊗W)=E(Q)⊗W. The action I⊗Q→T in its middle term
corresponds to q_ξρ_Q*:V(Q)→W. Consequently

    IM=T  if and only if  q_ξ(H(Q))=W.

This condition forces q_ξ to be onto.

## 2. An explicit presentation entirely over B

The functor E and the map ρ can be computed from a single map of B-modules.
Let Z=E_A(S)=D(eA), the injective envelope of S over A. Multiplication by u
on Z has rank one and image S: on the dual it is right multiplication by u
on eA, whose image is ku and whose kernel is rad(eA). In particular IZ=S.
Set

    Z₀=ann_Z(I)=D(eA/ku)=E_B(S),       C=Z/S.

C is a B-module since IZ=S. The natural map g:Z₀→C fits into an exact
sequence of B-modules

    0→S→Z₀ --g→ C --π→ S_f→0,                     (4)

where S_f is the simple at f. The cokernel is Z/Z₀, which is S_f by
duality from the right ideal ku. Thus g has simple kernel and simple
cokernel, and its domain is injective over B.

Applying Hom_A(Q,−) to 0→S→Z→C→0, and using injectivity of Z, gives

    E(Q)=coker[Hom_B(Q,Z₀) --g∘−→ Hom_B(Q,C)].     (5)

Indeed every A-map Q→Z lands in Z₀ because IQ=0. Under (5), ρ_Q is
induced by composition with π:C→S_f, using
Hom_B(Q,S_f)=V(Q)*. To see this directly, an extension representing the
class of h:Q→C is the pullback of Z→C along h. Multiplication by u
on a lift in this pullback is precisely the coordinate of πh, after
fixing the identification Z/Z₀≅S_f induced by u.

Thus the full subspace problem below retains the actual two-step exact
sequence (4), not an arbitrary vector-space functor on a finite additive
category. This is additional structure available for the general attack.

## 3. The exact subspace category

Let S_I have objects (Q,U), where Q∈mod B and U is a k-subspace of F(Q)
satisfying U+H(Q)=F(Q). A morphism (Q,U)→(Q',U') is a B-map b:Q→Q'
with F(b)U⊂U'. Composition is composition of B-maps.

There is a full, essentially surjective additive functor

    mod A → S_I

whose kernel ideal has square zero. It preserves and reflects isomorphism
classes and indecomposability. The module corresponding to (Q,U) has

    l(M)=l(Q)+dim F(Q)−dim U.                         (1)

To prove this, use the canonical sequence

    0→IM→M→Q=M/IM→0.

I²=0, so Q is a B-module, and IM is a direct sum of copies of S.
Its extension map q_ξ is onto on H(Q); assign U=ker q_ξ. A module map
induces b on the quotients and a on IM, and Yoneda compatibility says

    a q_ξ = q_ξ' F(b).

Hence F(b)U⊂U'. Conversely this containment defines a unique map a
on F(Q)/U→F(Q')/U'. Yoneda compatibility lifts (a,b) to a map of middle
terms. This proves fullness. Given any allowed (Q,U), take W=F(Q)/U
and the quotient as q_ξ. The corresponding extension has IM=S⊗W,
proving essential surjectivity and (1).

A map inducing b=0 also has a=0 because q_ξ is onto. Such maps are
exactly composites M→Q→IM'→M', so the kernel on this Hom space is
Hom_A(Q,IM'). Two kernel maps compose to zero. Isomorphisms in S_I
give isomorphisms on both endpoints and therefore on middle terms.
For endomorphisms we obtain

    End_A(M) / Hom_A(Q,IM)
      ≅ {b∈End_B(Q): F(b)U⊂U}.                      (2)

The kernel in (2) is square-zero. A finite-dimensional algebra is local
if and only if its quotient by a nilpotent ideal is local. Thus M is
indecomposable precisely when the stabilizer on the right is local.
This also proves preservation and reflection of indecomposability.

No abelian or exact structure on S_I is being asserted merely from its
definition. Formula (2) and the explicit quotient construction are what
will be used.

## 4. Length-one quotients and a first interval consequence

If U⊂U'⊂F(Q), then U' is allowed whenever U is. The identity on Q
and the quotient F(Q)/U→F(Q)/U' give a pushout epimorphism

    M(Q,U) → M(Q,U')

with kernel S⊗(U'/U). In particular dim(U'/U)=1 decreases length by
one. The new module need not be indecomposable: its stabilizer in (2)
has changed, and need not be a subalgebra of the old stabilizer.

There is a useful positive case. If Q is indecomposable, every M(Q,U)
is indecomposable. Indeed a decomposition M=M₁⊕M₂ induces a
decomposition of Q. If M₂/IM₂=0 then M₂=IM₂=I²M₂=0. Moreover all
integers from 0 through dim H(Q) occur as dim(F(Q)/U) under the
transversality condition. Choose a map H(Q)→k^t onto and extend it
linearly to F(Q). Its kernel is such a U. Consequently A has
indecomposables of all lengths in the interval

    [l(Q), l(Q)+dim H(Q)]                            (3)

for every indecomposable B-module Q. A complete flag above a chosen U
realizes the corresponding interval by actual simple-socle quotients.

When B is representation-finite these finitely many intervals are bounded.
Thus the unbounded part of the problem necessarily uses decomposable Q.
The reduction identifies precisely where interactions between endpoint
summands must enter; considering only indecomposable quotients cannot
resolve the representation-infinite case.

## 5. Why a unit-weight kernel alone does not prove no-gap

Even the abstract subspace formulation with a unit-weight quotient can
have persistent weighted gaps. Take the additive category of vector spaces,
F(Q)=Q⊕Q and H=F. Assign Q the artificial weight 4 dim Q. An object
is a quotient Q⊕Q→W, equivalently a jointly surjective pair of maps
Q⇉W. Its indecomposability is that of a Kronecker representation,
with assigned length 4 dim Q+dim W.

The familiar indecomposable Kronecker dimensions (r,r), (r+1,r),
(r,r+1), including the appropriate simple boundary, give only residues
0,4,1 modulo 5. Thus residues 2 and 3 remain missing even though a
change in the dimension of W changes the assigned length by one.
This is the same weighted-affine obstruction recorded in
[the valued-species note](2026-10-12-143834-valued-species-local-algebras-and-weighted-lengths.md),
Section 7.1, here with one weight equal to one.

The artificial weight 4 is not the composition length of the single simple
of the vector-space category. This is not an algebra counterexample.
Its point is narrower: a proof must use the actual exact sequences in
mod B and their compatibility with F and H. It cannot infer no-gap
from finite additive data, a unit-weight kernel and representation infinity
alone.

## 6. Application to the active campaign

For any minimal representation-infinite split algebra choose I as above
inside the last nonzero radical power. B=A/I is representation-finite,
so Sections 1–3 apply to a finite list of quotient indecomposables. This
does not require distributivity, gradings, a cover, standardness or a
classification of minimal-infinite algebras.

The general task now has a concrete formulation: find local stabilizers
of actual lengths (1) covering every positive integer, using the exact
module-category structure of B. Enlargement of U provides the literal
length-one operation, and (3) supplies its bounded starting intervals.
What is missing is a mechanism guaranteeing enough local stabilizers
when Q is decomposable. No such mechanism is proved here. This reformulation
has the same remaining strength as the original minimal-infinite problem.

The separate [affine E₇ construction](2026-11-11-230104-independent-affine-e7-bridge-no-gap.md)
shows one way to handle coupled summands: replace a relation by a kernel,
then follow reflection functors while retaining the actual length functional.
The present realization suggests testing such operations on the functors
F,H and on short exact sequences among the finite list of B-modules.
In particular (4)–(5) specify the extra structure which an admissible
replacement must respect: a map from an indecomposable injective with
simple kernel and simple cokernel, and the quotient map to that cokernel.
An arbitrary degeneration or associated grading is not asserted to preserve
these data or indecomposability.

## Canonical implications

Record the subspace realization as a reusable constructing-agent result,
with its square-zero kernel, length formula, and exact simple-quotient
operation. Keep the full independent no-gap campaign open. The new result
does not strengthen the field scope of known no-gap and has no priority claim.

The proof uses only elementary socle-ideal actions, Yoneda extensions,
finite-dimensional duality and local endomorphism rings. No new computation,
literature theorem, independent audit or manuscript edit supports it.
