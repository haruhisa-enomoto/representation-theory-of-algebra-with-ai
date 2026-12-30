# Exact simples at a finite stage and finite subobject lattices

Date: 2026-12-29T13:42:58+09:00
Agent: Codex, campaign lead
Status: proved/agent, pending owner check. No independent audit.

Work in the algebraically closed [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
at a sufficiently late stage S. Use the [two hearts and their common part](2026-12-29-124702-filtrations-at-every-stage-and-inverse-matrices-of-the-two-tilting-faces.md)
and the [bounds for shifted simples](2026-12-29-134258-morphisms-between-exact-simples-of-the-shifted-interval.md). Write

    ℰ=J^⊥∩V,     𝒟=G[1]∗J,      H₋=J^⊥∗J[−1],     H₊=G[1]∗V.

Use the exact structure on 𝒟 inherited from the tilted heart h=f[1]∗t.
The embeddings into H₊ and, after shifting by −1, into H₋ are exact and
reflect exact sequences, since these are triangles. Write A_i=L_i[1]
and B_s=R_s on the active indices as in the shifted simples note.

## The list of exact simples

There are finitely many isomorphism classes of exact simples of 𝒟.
They are distinguished by their classes in the ordinary Grothendieck
group. Their underlying ordinary dimensions tend uniformly to infinity
as S increases.

Indeed every exact simple W is either a module Q∈J or K[1] with K∈G,
by the standard sequence in h. Each Q has no nonzero proper submodule
in J since J is quotient closed. Each K has no nonzero proper quotient
in G by the dual argument. All these objects are bricks by the
morphism property in the shifted simples note.

First exclude bounded dimensions. A bounded K is eventually a negative
label, since any nonzero proper f-quotient has no nonzero quotient in
G and therefore belongs to f∩V⊆ℰ. The minimum dimension in ℰ tends to
infinity by stage escape. Dually any bounded Q is eventually a positive
label. These bounded lists are finite by the equal-class and exterior
label bounds recalled in the shifted simples note. For a fixed K take a
positive label P and a nonsplit extension with middle Y∈f as in the
proof there. Eventually P∈J and Y∈G since the two kernels exhaust the
two halves of the cut. Then

    0 → P → K[1] → Y[1] → 0

is a proper exact sequence in 𝒟. Dually a fixed Q is excluded. This proves
the dimension assertion.

Every such Q belongs to the ambient torsion class 𝒦 since J⊆t. Write
𝒦={}^⊥N₀ with N₀ fixed in f. For sufficiently late S one has N₀∈G.
Every nonzero map K→N₀ embeds, since its image is a nonzero quotient in
G. Thus all K are in 𝒦 on a tail as well. The equal-class test gives a
nonzero morphism for any two W of the same class. They have the same
shift by the signs of their ordinary classes. The morphism is epic in
H₊ by the shifted simples note, hence invertible by equality of classes.
Finally every W receives some A_i and maps to some B_s by nonzero maps.
Its class lies between [B_s] and [A_i] in the coordinates of the stage
simples, by the same note. This is a finite set.

## Subobjects supported on the positive vertices

Fix i and put Y_i=U_i/L_i in H₋. In H₋ the subobjects of Y_i belonging
to the Serre subcategory 𝒲=Filt(T_s) form a finite distributive lattice.
Each subobject is determined by its composition multiplicities. Dually
in H₊ the quotients of Z_s=rad(T_s) supported on the U-list have the
same properties. In particular for a sink of N this covers the entire
subobject lattice of Y_i, and for a sink of M the entire quotient
lattice of Z_s.

There is nothing to prove if Y_i=0. Otherwise we have in H₊

    0 → U_i → Y_i → A_i → 0

by rotating the lower-heart triangle. Let P be a proper H₋-subobject
of Y_i in 𝒲. The sequence P→Y_i→Y_i/P is exact in ℰ by quotient closure
there in H₋, so is exact in H₊. The map U_i→Y_i/P is nonzero because
U_i→Y_i is epic in H₋. Hence it is monic in H₊ by simplicity. Thus the
map P→A_i is monic in H₊ with quotient W in 𝒟 by torsion closure.
In H₋ this gives

    0 → L_i → W[−1] → P → 0.

The socle of W[−1] is L_i. Indeed its membership in 𝒟[−1] excludes
the T-list, and P has no L-factors. A nonzero 𝒟-subobject of W thus
contains this copy of L_i after shifting. Shifting back, the map A_i→W
factors through the subobject and is epic in H₊. This proves that W
is exact simple and hom(A_i,W)=1.

If two such P have the same class, their corresponding W are therefore
isomorphic, and the kernel in A_i is identical since the quotient map
is unique up to a scalar. The lift of that kernel to Y_i is unique
since Hom(P,U_i)=0 by signs. This proves the multiplicity assertion,
including the possible full subobject by length. There are only finitely
many classes. The indicated collection is closed under sums and
intersections by the Serre property, hence is a modular lattice. A
diamond is impossible since its three intermediate objects would have
the same class by additivity. It is distributive by the characterization
of distributive modular lattices. Duality gives the other assertions.
