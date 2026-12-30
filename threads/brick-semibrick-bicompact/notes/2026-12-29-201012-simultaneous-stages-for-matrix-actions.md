# Simultaneous finite stages for all matrix actions preserving the projective classes up to rank

Date: 2026-12-29T20:10:12+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Use the minimum model B⊂F, signs and stages of 2026-12-12-213539. For the existence of the required supporting weights use the exposed lists in [the support calculation](2026-12-29-164622-attainment-at-real-weights-and-extreme-rays-with-one-sided-lists.md). Work over an algebraically closed field in which the minimum model is taken. All modules are left modules.

**Theorem.** Fix a finite stage A. There are cofinally many genuine finite stages C containing A such that, simultaneously for all positive integers m and all unital k-algebra homomorphisms

    φ:F→Mat_m(F),           φ(B)⊆Mat_m(A),

which act on K₀(proj F) as m times the identity under Morita equivalence, one has

    φ(C) ⊆ Mat_m(C).

For any such C and any C-simple Y, the C-module obtained on Y^m by this matrix action is filtered by m copies of Y.

One can use a common increasing sequence of stages for fixed A. The construction includes arbitrary ordinary derivations bounded at B via the action in triangular matrices of size two.

## Preservation of the two signs

For any such map, even without the condition on projective classes, let R(X) denote X^m with B-action via φ|B for an A-module X. Then R sends t_A into t and f_A into f. Here is the argument adapted to columns. The B–A bimodule J={}_φ A^m gives

    F⊗_B J⊗_A F ≅ {}_φ F^m,

by epimorphy of B→F. There is no B–A bimodule map J→F⊗ₖF other than zero. Otherwise the induced F-bimodule map from the right module of finite rank displayed above would be nonzero. Right translations in the simple ring Fᵉ then give a surjection from finitely many copies onto Fᵉ, impossible by finite generation on the right. Take N a negative B-label, P a positive A-label. The bimodule N⊗D P embeds in F⊗ₖF since both labels embed on the indicated sides, and the maps are automatically linear over A on the side of D P. Adjunction therefore gives Hom_B(R(P),N)=0. This proves the first sign by filtering objects of the two halves by labels. Apply the same argument to the transpose map on opposite rings for the second sign.

Under the condition on projective classes one has [R(X)]=m[X] over B. Indeed the classes of the right projective modules φ(e)A^m and (eA)^m agree for every basal idempotent e of B by the lattice isomorphism from A to F and duality of finitely generated projectives. Tensor with X.

## Exposed torsion-free objects

Use weights a approaching a nonzero strict separator θ, with

    a[f]≤0,        a[U]=0 for some negative label U.

They exist by the negative version of the support argument. For each such a let 𝒟_a consist of all finite B-modules X in f with a[X]=0 and an embedding as a B-module into some left F-module. In particular U belongs to this class. Every finite submodule of an F-module lies in f by the perpendicular condition.

For every fixed stage L and all a sufficiently near θ, every X∈𝒟_a admits L. In fact embed X into a left F-module V and consider LX⊂V. The quotient LX/X is a quotient of (L/B)⊗_B X, hence of copies of L/B. The latter module lies in t. Every nonzero quotient of it has strictly positive a-weight whenever a is sufficiently near θ, by finiteness of the possible composition vectors. The same holds for quotients of sums of copies by filtering by successive images. But LX∈f, so a[LX/X]≤0. Hence X is L-stable.

There is a largest stage C_a admitting every member of 𝒟_a. Any such stage lies in S(U), the finite largest stage admitting U from 2026-12-15-235429. To verify closure under sums take X∈𝒟_a with an embedding into V as above. For each admitting stage L, this embedding is automatically L-linear since V∈t^⊥ and the defect factors through (L/B)⊗_B X. Thus X is stable under the sum, a stage. This also gives uniqueness of the action on X. The stages C_a are cofinal by the previous paragraph.

## Simultaneous matrix invariance

Take C=C_a containing A. If X∈𝒟_a and i:X→V is as above, then X is A-stable and R(X) embeds into V^m with F-action via φ. Its weight is zero by the projective hypothesis and it lies in f by sign preservation. Thus R(X)∈𝒟_a. In particular the image i(X)^m in V^m is stable under φ(C), by automatic linearity into the F-module. Hence i(X) is stable under every entry of φ(C).

Let E be the span of the entries of φ(C). Then L=C+C E C is a genuine stage. To see the left torsion assertion on L/C, take any left C-map l:L/C→N with N∈f_C. For fixed c∈C and fixed column index j form the B-map

    C/B → R(N),      x+B ↦ ( l(φ(x)_{ij} c+C) )_i .

It is well defined since φ(B) has entries in A⊆C and is zero since R(N)∈f. Hence l=0. Use the opposite transpose for the right sign. This gives both signs for L/B and multiplication is automatic by the tensor-square test. Since L admits every X∈𝒟_a by the stability already proved, maximality forces L=C.

The composition claim for C-simples follows from [R(Y)]=m[Y] and the lattice isomorphism from C to B.

## Fixed stage versions

The proof in fact shows that for any one of these C=C_a, the condition φ(B)⊆Mat_m(C) suffices, since the argument applies with A=C. Consequently all statements for S(U) in [twist deformations](2026-12-29-201012-deformations-of-the-inclusion-into-a-largest-stage.md) also hold with any sufficiently late C_a in place of S(U). For the orbit statement extend a map preserving all C-labels using the germ argument there. The extension acts trivially on K₀ by the simple classes and preserves C by the theorem with m=1. For the tangent statement extend a derivation with vanishing traces to F as there and apply the theorem to the unital homomorphism

    x ↦ ((x,D(x)),(0,x)) in Mat₂(F).

It has twice the identity on projective classes by its triangular form. The extension therefore preserves C.

Only the cofinality proof needs an exposed weight. In general let K be any set of vectors closed under positive integral multiples, and let 𝒟 be the finite X embedding into a left F-module with [X]∈K. If 𝒟 contains a label then the largest common stage C exists. The same proof gives φ(C)⊆Mat_m(C) whenever φ acts by m on projective classes and φ(B) has entries in C. One can also replace m times the identity by any composition action taking K into K. Taking opposite modules gives all dual versions.
