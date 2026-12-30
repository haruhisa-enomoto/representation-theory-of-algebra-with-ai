# A subspace at opposite scalar ends of a projective star

Date: 2026-11-23T09:51:20+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let H,K be the coefficient spaces of a rank-three E-finite projective orthant over an algebraically closed field, with dimensions d,e≥2 and a common source. Assume the leaf acts scalarly on H and the common source acts scalarly on K. If all changes between the leaves act by zero, this orthant reduces to the scalar-common orthant with one ordinary spoke and the original K. In particular it has finite presilting type for arbitrary d and e≤5. Neither of the two active local rings is prescribed. Taking opposites gives the common-target statement.

In a quotient-minimal counterexample, an infinite orthant with these opposite scalar ends must have all changes H→K ineffective, even when K→H is effective. In particular at (3,3), a nonzero H→K change already suffices for finite type.

## Two low coefficients impose simultaneous conditions on every pair of adjacent cuts

Transpose the multiplicity matrices at the leaves. The m columns at the H-leaf now span a general subspace of H⊗V with V of dimension x, the common multiplicity. We use H,K also for the coefficient copies in this convention, with the corresponding matrix actions. A full-rank collection of columns is determined up to its ordinary input bases by its span. The common ordinary basis acts on V at both leaves. All common radical changes on H can be chosen with arbitrary multiplicity matrices on V and act trivially on K.

Write R for the local image on H. The pure spoke shows that H is uniserial for R, by the [one-leaf Grassmannian test](2026-11-18-150826-two-step-projective-flags-with-maps-between-the-targets.md). Take a basis from top to bottom for its unique composition flag, so R is lower triangular with scalar diagonal. Put Dₐ={(j,i): i≤a<j} among its matrix entries, with D₀=D_d empty. We will show that the projection of rad R onto Dₐ∪Dₐ₊₁ is onto for every 0≤a<d.

Take x=2, one K-leaf copy and a two-dimensional quotient of its coefficient module for the low leaf action. Such a quotient exists by a composition series. With both interleaf actions zero this projection is equivariant. Enlarge the action of the low leaf unit group at multiplicity one to that of all lower triangular two-by-two matrices with a common nonzero scalar diagonal. The projected system still has an open orbit at every H-leaf size. The two vectors of the projected K-column are generically a basis of V. Normalize this basis by the common GL(V). Its stabilizer, acting on V, is the unit group of a local triangular algebra of dimension two. Order a basis of V to place its radical below the diagonal. The induced group on H⊗V is the unit group of

    k·I + I_H⊗kE₂₁ + (rad R)⊗End(V).

Indeed the off-diagonal V change is exactly the one compensated by the normalized low column, and all high radical blocks are independent. The group has an open orbit on the Grassmannian of (2a+1)-planes in H⊗V by the open orbit before normalization.

Order the basis first by the H layer and then by the V position. The coordinate cell of planes projecting isomorphically onto the first 2a+1 positions is invariant and affine. The effective group on this Grassmannian is unipotent, so its orbits in the cell are closed. The open orbit contains the coordinate plane. Its stabilizer is smooth, being the unit locus in the linear space of operators preserving that plane. The tangent therefore surjects onto the entries crossing this cut. From input V-position one to output V-position two the strictly lower H entries at the cut are exactly Dₐ∪Dₐ₊₁. Only the (rad R)⊗End(V) summand supplies such entries. This proves the simultaneous projection.

## The high subspace at arbitrary multiplicity

A surplus of H columns beyond dx splits. Otherwise write m=ax+p with 0≤p<x when x>0, allowing a=d and p=0 at the endpoint. At a general m-plane the projection onto the first a full V layers is onto. Its kernel injects into layer a+1, with image a p-plane P⊆V. At m=dx the entire plane is already prescribed. Below that endpoint we claim the high radical changes take the general plane to

    (the first a full V layers) ⊕ (P in layer a+1).

Fix P and a basis of V adapted to it. The fibre of the two projection conditions with this P is an affine graph chart over the displayed plane. In layer a+1 the graph component from P to a complement of P is zero. All graph entries from earlier layers to that complement, and from the displayed plane to later layers, are free. The group 1+(rad R)⊗End(V) acts on this fibre and preserves P. For each ordered pair of V-basis positions the graph entries occupy a subset of Dₐ∪Dₐ₊₁ on the H indices, since input and output high cutoffs are a or a+1 and the within-layer entry is absent. The simultaneous projection just proved fills them independently for every ordered pair. Thus the orbit of the coordinate graph has surjective tangent. It is open and, by closedness of unipotent orbits on affine varieties, equals the fibre. In particular the high radical removes all high data other than P, while fixing the low columns.

The full ordinary group GL(V) acts on P and on the K columns, and the effective common stabilizer of the normalized high problem is precisely the ordinary stabilizer of P on V. Every such ordinary basis preserves the displayed plane. Hence the remaining orbit problem consists of P⊆V together with the K columns and their original leaf operations. Represent P by one ordinary spoke with p independent columns. This is the asserted (1,e) system, with scalar common action and no interleaf changes. Its integral sizes all have open orbits: p<x follows by the reduction with m=p, p=x is the whole subspace, and p>x merely adds a split kernel. Setting one multiplicity to zero gives each pure face. Equivalently, realize it by the triangular algebra with scalar common corner, the two stated leaf rings and coefficients, and zero interleaf and reverse maps. Its other orthants have at most one active spoke, so this algebra is E-finite.

Each decomposition of the remaining data lifts by restoring a full V layer a times and then P, separately on each direct summand. The finitely many possible a and the formula m=ax+p then bound all indecomposable sizes whenever the (1,e) system is finite. For e≤5 this follows from the [five-map theorem](2026-11-18-151809-stable-brick-brauer-thrall-with-five-projective-maps-at-three-simples.md) and the [(5,1) theorem](2026-11-22-094826-finiteness-of-the-five-map-and-one-map-projective-orthant.md).

## A change out of the scalar leaf

Return to the original bimodules before transposing multiplicity matrices. A nonzero effective map b:H→K kills H rad C for the common ring C, since C acts scalarly on K. The uniserial cyclic right module H has simple top, so b has rank one. At a general differential, if x≤m the projective changes with coefficients in Db, for D the algebra on the two targets, fill the ideal of the line bH in the differential space. Indeed the one input coefficient matrix kˣ→kᵐ is injective and each subsequent target row can take arbitrary left multiples. The proof is exactly the [target image argument](2026-11-23-094409-removing-images-of-radical-operators-on-projective-stars.md#changes-from-the-target) with a rectangular radical block b in place of a diagonal one. The coefficient space cut out by the ideal is D(bH), since bH is a right C-module.

On the other hand the common ring contains an operator t regular on H. The uniserial flag has some radical operator nonzero on each consecutive subdiagonal, so over the infinite field a single operator has all these entries nonzero. Then t to the power d−1 has rank one on H and kills K. For x≥m the [source image argument](2026-11-23-094409-removing-images-of-radical-operators-on-projective-stars.md#changes-from-the-source) applies. Thus every indecomposable in this orthant descends to one of two fixed proper quotients. Both are brick-finite under quotient minimality. At (3,3) they are finite on this orthant without minimality, since the total spoke dimension drops to at most five.
