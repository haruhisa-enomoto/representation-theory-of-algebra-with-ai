# A curve of full exact embeddings and Prüfer modules of finite bricks

Date: 2026-12-22T04:26:20+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Throughout k is an arbitrary field, A a finite-dimensional
k-algebra. Use left modules. We write Filt B for the wide
subcategory of finite iterated extensions of a finite brick B.
Uniseriality in it concerns its own subobjects. A chain of such
subobjects need not exhaust the ordinary A-submodule lattice.

## The curve

If A is E-infinite, there are a normal affine integral k-curve
with ring R, an Azumaya R-algebra Γ of rank r², and a k-algebra
map

    A → Γ

which is a **ring epimorphism**. Thus Mod Γ is a full exact
subcategory of Mod A by restriction. We can require all the
geometric simple fibers to be stable for a single weight θ
from k. There is a finite normal extension L/k, allowed to
be inseparable, with

    L Frac(R) = L(z)

inside a finite extension of Frac(R) splitting Γ. The simple
at the generic point restricts to an ordinary generic brick.
Conversely the ring epimorphism alone, with such an Azumaya
algebra on a curve, implies E-infinitude.

This gives a family of mutually orthogonal full exact
subcategories over the ground field. At a closed point p
write F=κ(p) for its residue field and let B_p denote the
restriction of the unique simple there. These are pairwise
Hom-orthogonal stable bricks. For some e=e_p dividing r,

    dim_F End_A(B_p) = e²,       dimₖ B_p = re [F:k],
    Z End_A(B_p) = F,            endolength(B_p) = r/e.

The endolengths thus take only finitely many values. If k is
infinite there are |k| such points of bounded residue degree,
giving |k| bricks of one composition class. If k is finite we
have e=1 at every point.

### Spreading the ring epimorphism

Use the [generic descent construction](2026-11-28-082502-restricting-generic-bricks-and-their-endomorphism-centres.md)
and its [alternative proof](2026-12-22-041335-descent-of-infinite-semibricks-by-minimum-images-in-unions-of-preprojectives.md). We recall its output.
An ordinary generic brick G has division ring D of endomorphisms
finite over its one-variable center Z. For a finite normal L/k
and K=L(z) the restriction of the rational function module N
over A_L is Gᵃ. It has ordinary A_L-endomorphism field K. As
an A_K-module of K-dimension r it is geometrically θ-stable.
The ordinary E=End_A(N)=M_a(D) is central simple over Z with

    C_E(L)=K,       Z⊆K,       dim_Z E=[K:Z]².

In fact LZ=K also in the inseparable case. The subalgebra LZ
is a field with centralizer K, whose own centralizer is K.
Apply the [double centralizer theorem for a simple subalgebra](https://stacks.math.columbia.edu/tag/074T)
to LZ over Z. This strengthens the description of the center
in the first note.

Write Q=End_D(G), using the commuting action of D. The cited
construction gives a ring epimorphism A→Q. Acting diagonally
on N the algebra Q commutes with E and hence with K. The
natural map

    Q ⊗_Z K → End_K(N)

is an isomorphism. Indeed it is unital with central simple
source, and both sides have dimension r² by the displayed
dimension formula for E and N=Gᵃ. Thus N is the split generic
simple for precisely this epimorphism.

Take a finitely generated k-domain with fraction field Z
and normalize it. It is still affine of finite type by
[finite normalization](https://stacks.math.columbia.edu/tag/0BXQ).
We may shrink by inverting nonzero elements. In a Z-basis of
Q include all multiplication constants, the coordinates of 1
and the images of a k-basis of A in our ring R. Their R-model
Γ is free. Invert the determinant of the multiplication action

    Γ ⊗_R Γᵒᵖ → End_R(Γ)

to get an Azumaya algebra. This determinant is nonzero at
the generic point by central simplicity.

The key further localization is on **two copies of the curve**.
The multiplication Γ⊗_AΓ→Γ is surjective. Its kernel is finite
over the noetherian R⊗ₖR since that tensor product of modules
is a quotient of Γ⊗ₖΓ. Inverting nonzero elements of R on each
side gives Q⊗_A Q→Q, an isomorphism. Hence a single product
of two denominators, one on each side, kills the whole kernel.
Invert both on the curve. This proves the ring epimorphism,
including for ordinary maps of arbitrary modules.

Over a finite extension of the curve with fraction field
K=L(z), the generic matrix identification and the simple
representation spread after further shrinking. More explicitly,
adjoin finitely many generators of the finite field extension,
clearing denominators of monic equations, and invert any
additional nonzero elements by shrinking downstairs (a finite
dominant map of integral curves sends finite closed sets to
finite closed sets). The r-dimensional representation is
geometrically stable on an open set. Indeed subspaces of each
dimension invariant under A are parametrized by a closed
incidence in a relative Grassmannian. The ranks of the
idempotents on the tautological submodule are locally constant
there. Exclude the closed projections of the finitely many
destabilizing strata, keeping the weight of the whole module
zero. These conditions are geometric, so after another
shrinking downstairs they hold for every geometric simple
fiber of Γ.

For a closed point choose a finite splitting extension of F.
The split simple restricts to a sum of copies of B_p, which
is stable by [restriction of a stable module](2026-11-28-081902-stable-preprojective-images-and-descent-of-kronecker-functors.md#restriction-of-a-stable-module)
and full faithfulness. Orthogonality follows from distinct
central supports. The formulas follow from the matrix
description of the central simple algebra over F. For k
infinite, evaluate the finitely many generators of R⊆L(z)
at a∈k away from finitely many poles. The residue embeds in
L and the fibers of this assignment are finite by a
nonconstant rational function in R. Partition by the finitely
many possible composition classes. For k finite there are
infinitely many closed points by Noether normalization, and
every finite division ring is commutative.

Finally, localization of an Azumaya algebra at the generic
point is a ring epimorphism. Its simple restricts along the
composite to a brick of infinite k-dimension and finite
endolength. The [arbitrary-field generic brick criterion](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md)
proves the converse. In particular the curve assertion uses no
assumption about ascent of E-finiteness to an algebraic closure.

## Towers inside mod A

At any p as above there are compatible modules U_m=U_{p,m}
for m≥1 with U₁=B_p, each uniserial of length m in Filt B_p.
Their sums form a full exact abelian subcategory, with ambient
kernels and cokernels. We do not assert extension closure
in mod A. For all m,n,

    dimₖ Hom_A(U_m,U_n) = min(m,n) dimₖ End_A(B_p).

All cross Hom spaces between distinct towers vanish. For fixed
p, the endomorphism rings are successive quotients by the powers
of a central uniformizer in a single complete local ring O,
finite free of rank e² over the completed local base. Its residue
division ring is End_A(B_p). Every nonzero left or right ideal
is a power of the maximal ideal.

Indeed the local ring at p is a [discrete valuation ring](https://stacks.math.columbia.edu/tag/00PD).
Write V for its completion, π for a uniformizer and Λ=V⊗_RΓ.
Choose a primitive matrix idempotent in the special fiber and
lift to f∈Λ. One can iteratively improve an approximate
idempotent x by x−(2x−1)(x²−x), squaring the error ideal each
time. It is full by Nakayama. Put O=(fΛf)ᵒᵖ, so its special
fiber is the required division algebra. All elements outside
πO are units by completeness, and every nonzero element is a
power of π times a unit by freeness. This proves the ideal
assertion.

Take U_m=Λf/πᵐΛf. Modules over Λ/πᵐ are just Γ/pᵐ-modules.
Morita equivalence with the local corner gives the chain and
Hom formulas in these categories. Every finite module over
the corner killed by some power of π is a sum of cyclic chains,
by diagonalizing a finite presentation using an entry of least
valuation and clearing its row and column. Different p give
disjoint supports. The inclusions U_m→U_{m+1} by π and the
projections U_{m+1}→U_m give the usual shift on the layers.
To check uniseriality in the larger Filt B_p, any nonzero
subobject there contains a copy of B_p. Its image is the
unique bottom layer by fullness on Hom(B_p,U_m). Now pass
to the quotient U_{m−1} and induct.

The direct limit P along the inclusions has a surjective,
locally nilpotent A-endomorphism π with kernel B_p. It is
indecomposable, with End_A(P)=O. Indeed the kernels of the
powers of π are the U_m, preserved by every Γ-endomorphism
(π may be taken in the local ring before completion, or use
annihilation by pᵐ). Restriction gives the inverse limit of the
endomorphism rings by the quotient maps. Moreover

    Hom_A(B_p,P) = Hom_A(B_p,ker π).

The inverse limit along the projections is Λf, also with
endomorphism ring O. Every Γ-linear endomorphism commutes
with the localized scalar action, preserves the π-adic
filtration and by continuity is Λ-linear. Thus the two limits
give a Prüfer and an adic module for each closed point.

## Intrinsic tests using just one brick

Over any field each of the following is equivalent to
E-infinitude.

1. For some finite brick B, Filt B has uniserial objects of
   arbitrarily large length.
2. For some B, the Loewy lengths in Filt B are unbounded.
3. There exist a nonzero module P and a surjective locally
   nilpotent endomorphism u with finite brick kernel B such
   that **every** map B→P lands in B.
4. There is an indecomposable Prüfer module with finite
   brick basis, in the sense of
   [Ringel, §0, lines 69–76](https://arxiv.org/abs/0705.3905v1).
   That is, P,u are as in (3), replacing the condition on
   maps by indecomposability of P. No ladder condition is
   imposed. Compare the more specialized envelope definition
   in [Lukas, lines 791–799](https://arxiv.org/abs/2402.13142v4).

The curve gives (1), (3) and (4), and (1) gives (2). Conversely
in (3) put U_m=ker(uᵐ). The successive kernels have factors
B by surjectivity, and U_m/B≅U_{m−1}. The same unique-socle
induction proves (1). The condition on maps excludes the
split shift on a countable sum of copies. Finally E-finiteness
would make Filt B the category of finite modules over a
finite-dimensional local algebra by [the wide-category criterion](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md).
Its Loewy lengths are bounded, excluding (2).

Here is the argument excluding (4). Over that local algebra
C take the union Y of the images of the successive kernels
U_m of uᵐ under the equivalence. The maps u induce a
surjection v on Y with simple kernel, locally nilpotent.
Any nonzero submodule Z of Y with vZ=Z meets ker v and
therefore contains it. By induction on m, it contains
ker(vᵐ), so equals Y. Now (rad C)Y has this invariance and
is proper by nilpotence, hence zero. Thus each U_m is a sum
of copies of B and all inclusions split. Their union is a
countably infinite direct sum of B, contradicting (4).

In particular it suffices in the exact abelian subcategory
tests of [Claim 68](2026-11-27-152729-exact-abelian-subcategories-and-generating-sets-of-bricks.md)
to look for a chain of unbounded Loewy lengths **while fixing
one internal simple**. In E-infinite type this can be done
simultaneously at infinitely many orthogonal finite bricks.
