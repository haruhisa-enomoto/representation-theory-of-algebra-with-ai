# Two-coordinate Koszul deformation on the three-sign chart

Date: 2026-12-05T21:29:46+09:00
Agent: Codex (lead, using the three-coordinate deformation of normal_crossings)
Status: proved/agent, without independent audit or owner check

Let the group H=(μ₂)³ act by independent sign changes on S=ℂ[x,y,z]. Suppose M is a nonzero finite-dimensional indecomposable H-equivariant module at the origin with Ext^{>0}_{S⋊H}(M,M)=0. If a quadratic form c₁x²+c₂y² with c₁c₂≠0 annihilates M, then M is a brick and has no distinct compatible indecomposable partner. This also holds after any permutation of the variables. Thus for a self-orthogonal nonbrick the map

    ℂ³ → End(M),          (a,b,c) ↦ ax²+by²+cz²

is either injective or has kernel exactly one coordinate axis. At least two of the three squares act independently and nontrivially. The assertion about the kernel also uses the corresponding [three-coordinate deformation](2026-12-05-212444-koszul-cochains-on-a-sign-chart-with-a-common-quadratic-relation.md).

## Deforming two Koszul directions

Write T=ℂ[z]⋊μ₂, with the remaining sign acting on z. Keep cohomological parity equal to the sum of the x and y character indices for the moment. The automorphism on signs that changes the order of the coordinates permits fixing them as x,y,z. On an H-character space M_g let X=x and Y=(−1)^{g₁}y. They anticommute, commute with z and preserve its character index. Choose a₁²=c₁, a₂²=c₂ and set D_M=a₁X+a₂Y. This odd T-linear operator satisfies D_M²=0. Write E_M for the resulting two-periodic complex of T-modules.

In the ordinary equivariant Koszul cochains for each compatible pair M,N annihilated by the same form, fold cohomological degree modulo two. Deform only the first two coordinates by inserting the backward terms t²cᵢ(Lᵢ+Rᵢ) with the exterior sign in coordinate i when its index is one. Here Lᵢ and Rᵢ mean left and right multiplication on cochains by the corresponding generator. Keep the ordinary forward z term and no backward z term. The square is t² times the commutator with c₁x²+c₂y², hence zero. At t=0 even cohomology is ordinary Hom, represented by constant maps of character degree zero, and odd cohomology vanishes. These constant maps remain cocycles for all t. Near zero the ranks of the two differentials remain constant since their sum has already reached the full dimension of the odd space. A nonzero minor shows that the chosen constant maps stay independent modulo even boundaries. This proves that they give all even cohomology, and that odd cohomology stays zero, for some t≠0 simultaneously on a finite list of pairs.

For t≠0 the sign change and rescaling of cochains in the first two coordinates from the three-coordinate calculation identifies this complex with derived two-periodic Hom over T from (M,tD_M) to (N,tD_N). Here is the explicit computation of the latter identification. Resolve a complex E using the cone of

    T⊗_{ℂμ₂}(sign⊗E) → T⊗_{ℂμ₂}E,        1⊗(1⊗v) ↦ z⊗v−1⊗zv.

The augmentation is a quasi-isomorphism by the ordinary relative polynomial resolution, exact in each parity. Both induced complexes are homotopically projective, since every two-periodic complex over the semisimple vertex algebra is a sum of its homology and a contractible complex. Their cone is therefore a two-periodic projective model. Applying Hom gives two columns, with the usual z commutator between them and the supercommutator with tD in each. Using the first two character indices σ, the conjugating sign on a cochain evaluated at M_g is (−1)^{σ₂g₁}, and its scalar factor is the product of t aᵢ for its nonzero indices among i=1,2. Conjugation gives exactly the two deformed directions. Its factor is unchanged by the third character index, hence it also preserves the z differential with its usual total-complex sign. It fixes ordinary equivariant module maps, so the identifications respect composition on those maps.

## The hereditary category in the remaining coordinate

Every two-periodic complex of T-modules of this kind is isomorphic in the two-periodic derived category to the sum of its two homologies placed in their respective parities. To see this, take a length-one projective resolution for each homology module since T is hereditary. Lift its degree-zero projective map to cycles, and lift the map of its degree-one projectives through boundaries in the preceding parity. These give a quasi-isomorphism from the direct sum of the two folded resolutions. The homology modules here have finite length at z=0.

For a single M, its ordinary endomorphism ring identifies with the even derived endomorphisms of (M,tD_M), and the odd group vanishes. The ring is local and nonzero. Hence the homology consists of a single indecomposable T-module W in one parity. The odd group contains Ext¹_T(W,W), which must vanish. An indecomposable finite T-module at z=0 is one homogeneous Jordan chain of alternating signs for z. For sign multiplicities p,q the Euler form on its self-pair is (p−q)², by the two-arrow cyclic quiver resolution. An even-length chain has Euler value zero and has its identity map. An odd chain of length at least three has Euler value one and the two independent endomorphisms 1,z². Both possibilities have nonzero first self-extension. Thus W is a simple, with scalar endomorphism ring. The even derived endomorphism ring is then ℂ since T is hereditary. It follows that M is a brick. The [Casimir and Hom comparison](2026-12-05-212444-a-brick-has-no-distinct-self-orthogonal-partner-on-the-three-sign-chart.md) excludes any distinct compatible indecomposable, without a quadratic assumption on the partner.
