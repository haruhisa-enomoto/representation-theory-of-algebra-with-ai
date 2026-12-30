# External products on the rank-five Boolean lattice and three minimal coefficient ranks

Date: 2026-12-05T08:14:27+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Over every field, any mutually self-orthogonal family on the rank-five Boolean lattice has at most 32 members that are external products along a fixed coordinate. The 32 indecomposable projectives attain the bound. In an oversized family, each of the five coordinate cuts therefore has some member which is not an external product along that cut. An infinite family must contain an infinite subfamily all of whose members fail to split as external products along any of the five cuts.

Here a module on B₅ is a morphism of two B₄-modules in any chosen coordinate. An indecomposable is an external product along that coordinate exactly if its diagram is X→0, 0→X, or the identity X→X for an indecomposable B₄-module X. Thus at most 32 of the diagrams in the family have any of these three forms. Removing them for each coordinate discards at most 160 members.

More generally let H be a split algebra of finite global dimension for which every finite self-orthogonal family's classes in K₀(mod H) are linearly independent. In H⊗k(0→1) write S₀,S₁,P for the two vertex simples and the interval module on the two-vertex factor (label the two simples so Ext¹(S₀,S₁)=k). For pure members X⊠T of a mutually self-orthogonal family and each fixed T, their factors X form a self-orthogonal family on H, by Künneth and End(T)=k. Let U₀,U₁ be the rational spans in K₀ of the factors associated with the two simples. Since Ext¹(S₀,S₁)=k, Künneth in positive degrees forces every Hom and positive Ext from a factor in U₀'s family to one in U₁'s family to vanish. By bilinearity the two spans are left-right orthogonal for the Euler form. That form is nonsingular over ℚ because the projectives pair with the split simple classes by the identity matrix. Hence dim U₀+dim U₁≤n(H). Independence bounds the number of factors associated with P by another n(H). This proves the sharp bound 2n(H), attained by projectives. For H=kB₄ apply the [four-cube independence theorem](2026-12-05-060039-the-sharp-summand-bound-for-all-modules-on-the-rank-four-boolean-lattice.md).

## Least Boolean ranks for the current coefficient posets

The three coefficient posets in the Boolean constructions have least Boolean embedding ranks **9**, **9** and **10**, respectively, before assembling the full witness. This lower bound is for each specified coefficient poset by itself. Number the old 20 mapping-torus points from 0, add the marked old point as 20 in each of the first two posets, and in the third poset number the four upper duplicates 20,21,22,23 over 4,10,14,18. The nine-bit masks for the edge mark in order are

    48,160,96,288,188,227,364,314,80,384,476,467,118,422,510,503,121,425,509,507,140.

Those for the vertex mark are

    36,12,20,68,302,157,342,103,48,72,378,249,309,333,383,509,182,206,510,255,32.

For the collar, use the first twenty edge masks and append the old masks 4,10,14,18 each with an additional 512. Bit containment gives the stated posets.

For any ordered noncomparison (a,b), an order embedding into a Boolean lattice must have some coordinate containing a and excluding b. Noncomparisons (a,b) and (c,d) require different coordinates if a≤d or c≤b. The following lists of noncomparisons satisfy this pairwise condition, as one can check directly on the masks.

    Edge:   (0,10) (1,12) (2,7) (3,4) (5,14) (6,19) (7,15) (8,6) (12,18).
    Vertex: (0,10) (1,7) (2,4) (3,12) (5,14) (7,15) (10,19) (12,18) (20,5).
    Collar: (0,21) (1,12) (2,7) (3,20) (4,15) (8,6) (11,23) (13,19) (17,22) (21,14).

Even the unmarked twenty-point poset already needs nine bits, by (0,10), (1,12), (2,7), (3,4), (5,14), (7,15), (8,6), (10,19), (12,18) in the edge coordinates. These exact bounds leave room for constructions using another poset or coding different parts of a construction together.
