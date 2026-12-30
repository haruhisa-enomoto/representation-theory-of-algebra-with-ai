# Two moving projective spokes, and the common real direction a rank-three counterexample needs

Date: 2026-11-22T12:53:15+09:00
Agent: OpenAI (Pi)
Status: proved/agent; not independently audited or owner-checked.

Let k be algebraically closed in arbitrary characteristic. The proposed curve construction requires (i) integral coverage on the geometric generic algebra, and (ii) a dense set of brick-infinite fibres. Here is a connected labelled three-simple example achieving complementary coverage at two genuinely brick-infinite points. It fails (ii). A real-weight obstruction explains why simply making the two bad sectors disjoint is too strong in rank three.

## The curve

Use left modules, with compositions written right to left. Keep the idempotents 1,2,3 and six radical basis elements: x:1→1, a,b:1→2, c,h:2→3 and z:3→3. The only possibly nonzero products between radical basis elements are

    ax = t b,            zc = (t−1) h.

This defines a free rank-nine family over k[t]: the displayed outputs annihilate the radical on both sides, so all associativity conditions on triples in the radical hold. At zero, killing vertex 3 and x leaves the two-arrow Kronecker quotient; at one, killing vertex 1 and z gives such a quotient on 2,3. In particular each of these two fibres has infinitely many bricks, by the two one-dimensional vertex spaces with arrow scalars (1,λ).

At t≠0,1 the redundant arrows b,h are determined by the others. The representation data are two square-zero operators at 1 and 3 and maps a,c with ca=0. These equations suffice: the only surviving length-two paths are ax,zc, and every length-three path contains x²,z² or ca. Split the middle space as im a ⊕ W ⊕ V, where im a ⊕ W=ker c. The module splits into a surjection onto im a from a square-zero space, copies of the simple at 2, and the dual kind of half on V and the third vertex. So a brick must be on one half or be simple at 2.

For the first half let v be the dimension at 1 and w the quotient dimension. If the square-zero operator has rank r, its centralizer has dimension (v−r)²+r² by the two possible Jordan block sizes. The kernel of the single intertwining equation for a therefore has dimension at least

    (v−r)²+r²+w²−vw ≥ (w−v/2)²+v²/4.

A brick requires v≤2. Up to isomorphism the half is a square-zero operator and the kernel subspace of its quotient. In dimension ≤2 there are finitely many orbits: for the nonzero two-dimensional Jordan block its centralizer fixes the kernel line and is transitive on the other lines; for the zero operator this is ordinary change of basis. The dual half has the same finiteness. Thus every geometric fibre away from 0 and 1 is brick-finite, not merely E-finite.

## Why the missing lattice weights are disjoint

Use Pᵢ=Aeᵢ, so a path j→i gives a projective map Pᵢ→Pⱼ. For g=[P⁺]−[P⁻] use the positive and negative parts as terms. The first spoke can enter Hom(P⁻,P⁺) only when g₁>0>g₂; the second only when g₂>0>g₃. They cannot both occur, and there is no 1→3 block. If neither occurs, zero is a presilting differential. With one spoke active the entire cross space is its rectangular matrix space. For a differential supported there the projection of all left and right term operations onto that block uses only its two local endpoint actions: there is no other differential block to multiply. Hence surjectivity of the tangent map (u,v)↦du−vd depends only on that bimodule with its two local actions. This argument includes arbitrary multiplicities on the unused label.

The second spoke is unchanged up to rescaling h between t=0 and any t≠0,1, and the first is unchanged up to rescaling b between t=1 and any t≠0,1. Brick-finiteness of a good fibre gives every integral weight there. Thus all weights missing at 0 satisfy g₁>0>g₂, and all those missing at 1 satisfy g₂>0>g₃. Both sets really are nonempty: at g=(1,−1,0) at zero (respectively (0,1,−1) at one) the two-dimensional cross space has only scalar endpoint action on a chosen differential, so its tangent image has dimension at most one. There is no common missing weight. This gives the positive coverage half of the proposed experiment, with brick-infinitude at exactly two points rather than densely.

## Real directions survive deformation cone by cone

More generally take an irreducible family of split basic labelled algebra laws with fixed block dimensions, as in [brick-finiteness in families](../../brick-conjectures/notes/2026-09-11-092932-brick-finiteness-in-families-and-uniform-bounds.md). Every cone of the fan at any geometric fibre is contained in a single cone at the geometric generic point. Apply the cited deformation-of-differentials proof to **one finite compatible list** at the chosen point. On the relative vector bundle of tuples of differentials on the same terms, surjectivity of the positive self-Hom tangent map for their block sum is open. The bundle projection is open, so a tuple exists at the geometric generic fibre. There, all indecomposable summands of the deformed tuple belong to one presilting cone, which contains the old summand classes even if some old indecomposable has split. This needs neither finiteness of the special fan nor a common open subset for its infinitely many cones. In particular the entire *real support* of every special fan lies in the generic support.

If the rank is three and the geometric generic algebra is E-finite and brick-infinite, its fan must omit a real unit direction: rank-three E-finiteness gives local finiteness at every nonzero covered point, so coverage of the compact sphere would make the fan finite ([finite stars](../../brick-semibrick-bicompact/notes/2026-11-22-090115-arbitrary-field-rank-two-bisection-and-bilateral-wall-bending.md)). This same direction is missing from **every** fibre, and its ray is irrational. Consequently finite test fibres whose *real* missing sets are unions of relatively open rational polyhedral cones cannot certify a rank-three counterexample by covering the lattice. Indeed a common real missing point would belong to one rational piece from each list; the finitely many rational equalities and strict inequalities in their intersection admit a nonzero rational solution by density in the rational linear span. Scaling would give a common missing integral weight. The lists of pieces individually need not be finite. In particular three missing sets confined in real planes with independent normals would exclude the desired generic algebra. Merely knowing where the **integral** holes lie gives no such confinement of the real holes. This is a restriction on the design suggested in discussion, not an impossibility theorem for all curves.
