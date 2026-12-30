# First extensions after imposing arbitrary relations on the section of the terminal disk

Date: 2026-12-05T22:07:28+09:00
Agent: Codex (compatible_sections)
Status: proved/agent, without independent audit or owner check

Let D be the collapsed disk of weight R≥4, let q be its second colored site of numeric level R and height zero, and let x be the same site one height higher. The vertical d:q→x is the only outgoing arrow at q. Let S be obtained by freely adjoining a right inverse to d. For each old disk module L_i, choose any such section s_i, giving an S-module. For every ideal I of S annihilating the chosen modules, and each ordered pair of the specified labels (including a member paired with itself), one has

    dim Ext¹_(S/I)(L_i,L_j) ≥ (2·3^R−3)ij.

For I=0 one has the stronger lower bound (N−3)ij, with N=3∑_{l=0}^R (l+1)3^l. Thus at R=4 the two bounds are respectively 159ij and 1638ij. None of the resulting lifts is rigid, even after arbitrary relations on the section and on the old algebra. The conclusion concerns the old marked modules, with their original dimensions at every old vertex.

## What relations on a section impose on a first extension

Write B for the corner omitting q,x, U for the right B-module of paths into q and V for the right B-module of paths into x. Taking the basic algebra of S replaces q,x by two independent sinks K,W with path rows U,V, respectively. Indeed for a split epimorphism M(q)→M(x), its two coordinates are K=ker d and W=M(x). The map at the K row is the projection 1−s d on each old incoming map into q. The W row is the old incoming map into x. Conversely, the B-module and these two row maps reconstruct the split epimorphism with all its old actions. The ideals and their quotient module categories correspond under this Morita equivalence.

For each i write X_i=L_i|B, W_i=L_i(x), K_i=ker(d_i:L_i(q)→W_i). Let P be the submodule in the kernel-sink path row determined by I, namely e_K I e_B in the basic model. Define

    gamma_i:P⊗_B X_i → W_i,     p⊗z ↦ d_i(pz).

Since I annihilates the marked lifts, pz=s_i gamma_i(p⊗z) in L_i(q). In particular the subspace spanned by such pz meets K_i trivially.

The space of first extensions between two marked lifts over S/I is

    Hom_k(W_i/im gamma_i,K_j) / im(delta_ij),
    delta_ij(f)=f_q s_i−s_j f_x,       f∈Hom_D(L_i,L_j).

Here the image is regarded in the indicated Hom space. To see this, any such extension splits over D since Ext¹_D(L_i,L_j)=0. In a splitting its new section consists of the two diagonal sections and an off-diagonal map phi:W_i→K_j. In the basic coordinates the only path actions that change are those in the K row, where the off-diagonal entry on p is minus phi composed with the old evaluation of dp. Consequently imposing the entire ideal is equivalent to phi gamma_i=0; the diagonal summands already satisfy its relations in B and at the W sink. This also shows directly why every delta_ij kills im gamma_i. Changes of the chosen splitting are precisely the maps delta_ij above. Ordinary Baer addition adds the maps phi.

In a general triangular algebra of this form there is a sufficient way for an imposed row relation to retain every extension between given rigid marks. Suppose P⊂U has projective dimension at most one, U and V have projective dimension at most two over B, and gl.dim B≤3. If P⊗ᴸ_B X_i→W_i is a quasi-isomorphism and lifts have been chosen as above, take rows U/P,V. Their projective dimensions are still at most two, so the resulting algebra has global dimension at most three. To see the extension comparison, take the homotopy fiber computing Hom between triangular diagrams via the two diagonal blocks and their row bimodules. Comparing rows U/P and U gives a triangle from derived Hom over the quotient to derived Hom over S with third term RHom_k(P⊗ᴸ_B X_i,K_j)[−1]. Comparing the free-section Hom fiber to the old one gives the section variation Hom_k(W_i,K_j)[−1], since the original two-site restrictions are split epimorphisms, injective over the one-arrow algebra. The map between the two variation terms is precomposition by gamma_i, as one sees from 1−s_j d_j on the ordinary actions, or by resolving X_i in the row. Hence the quasi-isomorphism recovers the original derived Hom on this list. The following calculation excludes this condition and indeed excludes all first-extension repairs by ideals in the present disk.

## The augmentation bounds the old commutators

The positive value W_i has a basis of the words with exactly one of the three positive crossings c_r, with all other letters among the three diagonal x generators, acting on the initial space V_i at the first origin. These words have numeric cost at most R. There are l+1 positions for the crossing among l diagonal letters and three choices for every letter including the crossing, giving dim W_i=Ni. All base completions are unique. In particular every map f_x is induced by its map on the first initial space.

The augmentation epsilon_j:L_j→Z_j to the original degree-zero constant diagram induces K_j↠V_j with kernel the boundaries at q. For f:L_i→L_j, the composite epsilon_j f, as a graded horizontal map, is determined by its values on the free generators of L_i. These are two initial generators in degree zero and the one-form generators for each letter g in degree |g|−1. Only the three one-form generators of the c_r have degree zero as well. Restriction to the full resolution and its corner preserves all maps on the marks by the projective-support calculation. On the two initial spaces epsilon_j f induces the same scalar on both sides when i=j, and zero when i≠j, by the two-branch calculation for the irreducible Lie modules. The first origin has no boundaries and consists of V_i, so this is the map on that entire site and hence the map induced on W_i. Subtract the scalar identity on a self-pair. Now f_x and both initial components vanish, leaving at most three arbitrary matrices V_i→V_j. In particular the projected commutators epsilon_j delta_ij span a space of dimension at most 3ij. Every map W_i/im gamma_i→V_j lifts linearly through K_j. We have obtained

    dim Ext¹_(S/I)(L_i,L_j) ≥ j·codim_Wi(im gamma_i) − 3ij.

For I=0 this already proves the claimed bound.

## The words with R letters after the crossing

Project W_i onto the words with all R diagonal letters after c_r, and none before it, retaining their input coefficient in V_i. The image has dimension 3^(R+1)i. Only the first origin can contribute to this projection on im gamma_i, and its contribution has dimension at most 3^R i. We give the details, using output normal form for ordinary paths: a horizontal word, or a horizontal word with an output vertical. The latter terms disappear upon postcomposition with d.

At an input on the second plain sector no colored letter acts on the marking before its pure color change. The marked vectors at a plain second site have no c crossing or c one-form generator, and all their continuations on the second block have the same property. They cannot contribute.

At a colored numeric-1 site of height zero, all paths to q are closed degree-zero horizontal words in the x's, since a negative letter needs cost R. For p∈P at this site, acting on the base-padded second initial generator gives a closed vector. It must vanish, as p maps all marked vectors into the section. Distinct horizontal words acting on this free initial generator are linearly independent. Thus p=0. At numeric 0 and height zero, any such p has form w+∂r', with w a combination of horizontal words and r' a linear combination of the three cost-R diagonal relation letters. Evaluating on the same closed initial generator gives w=−d_h r' in the horizontal word basis, where d_h is the dg differential of the diagonal. Each d_h r' uses at most two x's. At numeric 0 the marked vectors use no numeric-cost letters. Thus d_i p gives no component having R output letters. At numeric 0 and height one the only paths to q are r' and d_h r' again consumes at most two letters; the marked fiber there is closed in height one. Height two cannot reach q. At numeric 1 and R a negative-height input could reach height zero only by an output vertical, and a positive-height input would need a negative letter which does not fit. The site q itself is outside B. These checks exhaust the colored possibilities. The terminal plain arm cannot return to the colored sector.

At an input on the first original vertex all words acting there precede the crossing. If the numeric level t is positive, at most R−t cost can be spent on output x's. At a negative height, the horizontal path leading to q could be c_r with degree-zero letters when the height is −1. Its horizontal differential is zero, so the only remaining term applies the differential to the input before the crossing and adds no output letters. From still lower height no pure horizontal word can reach q. At height zero, a horizontal path contributing a c word to its derivative must use a c_x, or a c_r and one negative diagonal r. The latter pair has cost R, and so is impossible when t>0. The c_x has cost one, and its derivative uses at most one x in addition to a c_r: it is obtained by cutting the quadratic-linear diagonal relations in the dual of the untwisted one-form resolution. Thus even after differentiating, there are at most R−t output letters. The marked first block has no positive heights.

It remains to take t=0, where only height zero is occupied on the first original vertex. The initial generator is closed. A c_r with a diagonal r produces at most two x letters on differentiation, too few at R≥4. For a c_x path to contribute R output letters it must have R−1 x letters all after that c_x, and none before. The span of these old paths, evaluated on V_i and differentiated, has dimension at most 3·3^(R−1)i. The ordinary p crossings have no c in their differentials. This proves the asserted upper bound on the projection of im gamma_i.

Consequently codim_Wi(im gamma_i)≥(3^(R+1)−3^R)i. The augmentation estimate proves the theorem. Allowing a new auxiliary vertex, a new arrow other than a section, or a different module on the old vertices would require another comparison.

The [collapsed weights and projective corner](2026-12-05-152830-a-fourth-extension-in-the-resolution-disks-of-the-infinite-family.md), [two-branch cochain calculation](2026-12-04-005911-linear-growth-from-truncated-lie-cochains.md), [free generators and word bases](2026-12-04-020743-infinite-self-orthogonal-families-of-projective-dimension-three.md) and [surjective terminal differential](2026-12-05-164951-simultaneous-projective-and-injective-dimension-three-in-the-disk-family.md) specify the marked modules. The [section comparison](2026-12-05-215843-adjoining-a-section-to-the-terminal-disk-differential.md) gives the exact ambient dimension.
