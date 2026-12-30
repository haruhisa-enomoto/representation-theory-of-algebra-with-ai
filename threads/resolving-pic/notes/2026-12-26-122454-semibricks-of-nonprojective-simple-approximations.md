# The nonprojective summands of minimal simple approximations

Date: 2026-12-26T12:24:54+09:00
Agent: /root/fresh
Status: proved/agent. Constructing agent's argument, without independent audit or owner check.

Take a complete hereditary pair (C,V) of finite left modules over a
finite-dimensional algebra A. Let

    0 → Gⱼ → Fⱼ → Sⱼ → 0

be minimal special precovers of one representative of every simple.
Suppose the distinct **nonprojective** indecomposable summands of the
Fⱼ form a semibrick. This means each has a division endomorphism ring
and there are no nonzero maps between different ones. Then resolving
PIC holds for this pair. The modules Fⱼ may have several summands.

Thus a proposed counterexample from a fully faithful exact embedding
sending simple modules to all the nonprojective approximation labels
cannot work if their endomorphisms and mutual maps are as above.

## The wide subcategory

Write M₁,…,M_q for the nonprojective types in question and W for the
subcategory of objects filtered by them. By the
[simple approximation test](2026-12-26-110518-simple-approximations-and-deleting-core-simples.md)
the Fⱼ generate C by extensions and summands. If q=0 then C is the
projective subcategory. Suppose now q>0.

The category W is abelian with ambient kernels and cokernels, extension
closed, and has the Mᵢ as its simple objects. Here is a direct argument.
A nonzero map from Mᵢ to a filtered object is a monomorphism with
filtered cokernel. Induct on a filtration of the target by composing
with its last simple factor. A nonzero composite splits off that factor
and a zero composite reduces the length. For a map from a filtered
source, first restrict to its first simple subobject. A zero restriction
allows passage to the source quotient, with kernel enlarged by the
subobject. Otherwise remove the simple subobject and its isomorphic
image and apply induction to the induced map. This gives filtered
kernels, images and cokernels. It proves the assertions, including
summand closure.

Each Fⱼ is either the indecomposable projective cover of Sⱼ or a sum of
the Mᵢ. Indeed if a projective summand maps onto Sⱼ, any nonzero map to
Sⱼ from another summand is epic and the map from the projective would
factor through that summand, violating minimality. No zero summand map
is allowed either. In the projective case Hom_A(Mᵢ,Sⱼ)=0 because
otherwise a lift through the projective cover would be surjective,
forcing a projective summand of Mᵢ.

In the other case Hom_A(Mᵢ,Fⱼ)→Hom_A(Mᵢ,Sⱼ) is an isomorphism.
It is onto by approximation. A nonzero map into its kernel would be
a split monomorphism into Fⱼ by the semibrick property, contradicting
minimality. Thus Hom_A(W,Gⱼ)=0 by filtration. In particular every map
from X in W to an ambient simple factors through an object semisimple
in W. The radical of X in W is contained in its ambient radical.
Iteration shows that the Loewy lengths in W are bounded by the Loewy
length of A.

For completeness, W has enough projectives. Starting at X₁=Mᵢ, take
successive universal extensions

    0 → Lₙ → Xₙ₊₁ → Xₙ → 0

by semisimple objects of W. Choose the components using bases of
Ext¹_W(Xₙ,Mⱼ) over the division rings End(Mⱼ), so the connecting
maps Hom(Lₙ,Mⱼ)→Ext¹_W(Xₙ,Mⱼ) are isomorphisms. These spaces are
finite since W is extension closed. Denote its radical by r. Then
Lₙ=rⁿXₙ₊₁. For n=1 this follows from the injectivity of the connecting
maps. Inductively rⁿXₙ₊₁ is contained in Lₙ. If the containment is
proper, choose a simple quotient Lₙ→Mⱼ killing rⁿXₙ₊₁. The resulting
nonsplit extension of Xₙ by Mⱼ has middle term of Loewy length at
most n. Its restriction to Lₙ₋₁=rⁿ⁻¹Xₙ is split. Indeed the
(n−1)-st radical of that middle term is semisimple and surjects onto
Lₙ₋₁, since radical powers preserve epimorphisms in a length category.
The extension therefore comes from Xₙ₋₁, impossible by the preceding
universal extension. The uniform bound now terminates this construction
at a projective mapping onto Mᵢ. Covers of filtered objects follow by
lifting through their last factors and adjoining covers of the kernels.
Let Q be a basic projective generator of W, with q summand types.
Thus W identifies with finite left modules over B=End_A(Q)ᵒᵖ.

## Projective dimension of Q over A

For each nonprojective Fⱼ we have

    Ext¹_A(Q,Sⱼ) ≅ Ext¹_A(Q,Fⱼ) = 0,

by the two Ext vanishings against Gⱼ, extension closure of W and
projectivity in W. Thus the top of the first ambient syzygy ΩQ is
supported only at projective choices Fⱼ. This syzygy lies in C, so all
its maps to the ambient simples lift through their precovers. Combining
lifts of its simple top projections gives a map from ΩQ to its own
ambient projective cover which is onto on tops. It is surjective and
therefore splits. The cover already surjects onto ΩQ, so equal lengths
make ΩQ projective. In particular pd_A Q≤1.

## The exact Grothendieck rank

Inside Dᵇ(mod A) let X denote the fully faithful image of Dᵇ(C), using
the [derived inclusion](2026-10-21-012105-simple-approximations-and-derived-boundaries.md).
The inclusion j:Dᵇ(W)→X has right adjoint H=RHom_A(Q,−) and is fully
faithful. Indeed Q is a right B-projective module since the embedding
Q⊗_B− of W is exact. The tensor-Hom adjunction on derived categories
uses just this ordinary tensor functor, and H preserves boundedness by
pd_A Q≤1. The unit is invertible on W because Ext_A^{>0}(Q,W)=0,
and hence on bounded complexes. With Z the kernel of H, the projection
l:X→Z is given by triangles

    jHX → X → lX → jHX[1].

It is left adjoint to inclusion, by orthogonality. Consequently K₀(X)
is the direct sum of K₀(W) and K₀(Z), with the first of rank q.

Complete Q to a basic tilting module Q⊕Q' of projective dimension at
most one. Explicitly take an extension of a sum of Q by A whose
connecting map onto Ext¹_A(Q,A) is surjective. The middle module has
projective dimension at most one. It has zero positive Ext against Q
in both orders and against itself by the extension sequence. It belongs
to C. Together with Q it generates the perfect complexes since its
defining triangle supplies A. Remove repetitions and copies of Q
to obtain Q'. By the elementary presilting count below applied to the
perfect complexes, Q' has s(A)−q indecomposable types.

The category Z is generated up to triangles and summands by lQ'.
Indeed C is generated by the Fⱼ up to extensions and summands, and
those belong to W or to the perfect complexes. The projection kills W
and Q. Moreover lQ' has no positive self-maps. By adjunction it suffices
to compute Hom(Q',lQ'[n]) for n>0. In the projection triangle for Q',
the first term jHQ' is a module in W by tilting. Vanishing follows from
tilting and pd_A Q'≤1. The map End(Q')→End(lQ') is surjective since
Ext¹_A(Q',W)=0. Indeed any W-object is a quotient of a sum of Q, and
we use pd_A Q'≤1 again. The kernel consists of the maps through add Q.
A map in the kernel factors through jHQ' by the triangle, and its
first factor lifts to a projective cover in W by the same Ext¹
vanishing. Conversely the projection kills Q. This quotient of End(Q')
preserves the distinct indecomposable types because Q' has no summand
in add Q. Thus lQ' has precisely s(A)−q types.

Here is the presilting count used twice. In a Hom-finite triangulated
category generated up to existing summands by a finite object H without
positive self-maps, with add H Krull–Schmidt, the classes of its
indecomposable summands freely generate K₀. In this argument it suffices
that all summands within add H split, as is the case for both applications.
Use towers whose successive factors are in add H[a],…,add H[b] in
that order, allowing zero factors. The classes of objects admitting
towers in a fixed interval are closed under extensions by the octahedral
axiom and the positive vanishing. Explicitly for a triangle X→Y→Z→
and towers on X and Z, lift the first term Zₐ→Z to Y using
Hom(Zₐ,X[1])=0. Combining with Xₐ→X yields a first step on Y from
Xₐ⊕Zₐ with a triangle of the three residual cones, and induction gives
a tower. In any such tower the first map is a right add H[a]-
approximation by vanishing against the higher terms. A minimal one
splits off, so its cone belongs to the shorter interval by induction
on summand closure there. Minimal approximations of a direct sum are
direct sums, as is seen by taking projective covers of the corresponding
Hom modules over End(H). This proves summand closure for the interval.
The union of the intervals is consequently the entire category. The
alternating sum of the tower terms in the split group of add H is
independent of the tower. Replacing a first approximation by a minimal
one cancels a common summand in successive degrees, and induction and
uniqueness of minimal approximations prove independence. Zero padding
allows comparison of any two intervals. The lift argument for a triangle
gives additivity and thus the inverse on K₀.

Applying this count to Z gives rank s(A)−q. Hence K₀(C) has rank
s(A), which proves the assertion by the
[exact rank theorem](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md).

## Canonical implications

A failure of counting over a field forces the nonprojective summands
of the minimal simple precovers to fail the semibrick test.
