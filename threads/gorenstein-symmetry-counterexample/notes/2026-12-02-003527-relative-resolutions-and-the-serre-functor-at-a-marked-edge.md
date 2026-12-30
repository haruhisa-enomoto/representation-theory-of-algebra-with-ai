# Relative resolutions and the Serre functor at a marked edge

Date: 2026-12-02T00:35:27+09:00
Agent: Codex
Status: proved/agent. Independent audit and owner check pending.

Let K be the d-arrow Kronecker quiver (d≥3) with arrows W from top to bottom. On a cyclic Frobenius algebra as in the [coloured construction](2026-12-02-001428-a-one-sided-finite-approximation-at-a-nonbrick.md), mark every vertex simple and choose at each edge a finite basic sum U of regular K-modules. Allow U=0. Take at least three colours, or the [local folded algebra](2026-12-02-001201-relative-resolutions-for-two-regular-bricks-with-one-morphism.md) with a nondegenerate form. Let E be the conventional endomorphism algebra of the generator consisting of the regular module and these marked summands. Empty edges have no local endomorphism algebra. For the others write H=End_K(U), and X,Y for the top and bottom as left H-modules. All modules and algebras are finite-dimensional over their field.

* If each H is Iwanaga–Gorenstein, E has symmetric finiteness.
* If there is an empty edge, a counterexample E with finite left regular dimension would already give a strictly smaller counterexample H, with finite left regular dimension.

These conclusions concern the indicated regular lists with all vertex simples marked. The obstruction at an edge comes from a duality between its top and bottom rather than just their dimensions.

## Local resolutions

Use the Kronecker modules P₁=(k,W), I₁=(W*,k), I₀=(k,0), I₂=τI₀. The tests for primitive injectives at this edge are I₂ and τU_j for the summands U_j of U. The relative resolution of such a test or of I₁ uses right approximations by the generator. By the graded approximation and splitting arguments in the two notes above, its degree-zero part gives a projective H-resolution of L_Z=Hom_K(U,Z). When L_Z has finite projective dimension, one can carry out this resolution using sums of U_j and bottom simples, appending ordinary free covers when the top is missed. Each appended top generator splits off one I₁ at the next colour in the kernel. Indeed one first includes the full radical of the target in the image of the proper modules and bottom simples. Projection from the kernel onto the radical of the appended projective then has a section: lift its first radical layer by vectors whose correction lies in the bottom of a proper module. Multiplication on this correction is zero. The residual same-edge kernel continues the H-resolution. All other degree-shifted maps into the target factor through its radical. In the folded case “next” means the same edge.

Say that Z resolves internally when no such free cover is needed. When L_Z is perfect, this is equivalent to the canonical evaluation being an isomorphism

    L_Z ⊗ᴸ_H X → Z_top.

Indeed on a term Hom_K(U,U_j) evaluation identifies its tensor with the top of U_j. A resolution lifting the projective H-resolution may freely add bottom simples to cover radicals without changing its top complex or its degree-zero Hom from U. Exactness on tops gives surjectivity at each step, with at most a bottom semisimple kernel after the last step. Conversely an internal resolution gives just this exact top complex. A finite relative resolution, including one that uses other colours, always implies finite pd_H L_Z, by restriction to the degree-zero part of the homogeneous resolution as in the coloured construction.

Finite left dimension of E implies finite pd of the L_Z for I₂ and τU_j. If H has finite left regular dimension, X and Y then both have finite injective dimension over H, by the four-term action sequence at the end of the [nonbrick note](2026-12-02-001428-a-one-sided-finite-approximation-at-a-nonbrick.md). If H is Iwanaga–Gorenstein they also have finite projective dimension. In those circumstances all the L_Z, including L_{I₁}=DY, are perfect on both orientations of the edge. On the original edge use

    0 → L_{I₂} → (DY)^d → DX → 0,
    0 → L_{τU_j} → (DY)^(d a_j) → (DX)^a_j ⊕ (DY)^b_j → D(H e_j) → 0,

where (a_j,b_j) is the dimension vector of U_j and H e_j=Hom_K(U_j,U). These are the cochain complexes of the hereditary quiver with Serre duality. The first comparison onto DX is surjective by the zero joint kernel on X. For the opposite edge replace (H,X,Y) by (Hᵒᵖ,DY,DX). If an incoming I₁ has finite relative dimension and all local primitive tests do too, the same sequences first give finite pd DY, then finite pd DX, and finally finite pd D(H e_j) for every j. In particular H has finite left regular dimension without any prior assumption on H.

## All the primitive tests at one edge

Assume H is Iwanaga–Gorenstein, and that X,Y have finite projective and injective dimensions. Write S_H X = D RHom_H(X,H), the derived Nakayama image. On perfect left complexes S_H is fully faithful and identifies them with bounded injective complexes. For a nonempty edge, internal resolution of I₂ and all τU_j is characterized by the following data. Write T=RHom_H(X,Y).

1. For some integer r≥0, there is a functional λ:T→k[−r] for which the Serre-dual morphism Y[r]→S_H X is an isomorphism.
2. The arrow inclusion W→T fits into a triangle W→T→k[−r]→W[1], with second map λ.

In particular the criterion is unchanged under passage to the opposite. For r=0 the arrows span a hyperplane in Hom_H(X,Y), higher Ext vanishes, and its normal must give an isomorphism. Here X is projective and Y injective. Indeed a perfect module of positive projective dimension n has Extⁿ(X,H)≠0, as one sees from its minimal projective resolution. For r>0 the arrows span Hom_H(X,Y), with one additional extension in degree r.

Here are the derived comparisons. Set V=RHom_H(X,H), P=V⊗ᴸ_H U in Dᵇ(K), and e:P₁→P the map from the identity of X. The two vertex complexes of P are RHom_H(X,X) and T. Let C be the cone of e and B its bottom complex, cone(W→T). For a target Z the top evaluation is the composite

    Hom_K(U,Z)⊗ᴸ_H X → RHom_K(P,Z) → RHom_K(P₁,Z).

The middle term is RHom_K(U,Z)⊗ᴸ_H X by perfect duality for X. For Z=I₂ the first map is an isomorphism since Ext¹_K(U,I₂)=0. This vanishing follows by Serre duality from Hom_K(I₀,U)=0. Thus the test says RHom_K(C,I₂)=0. The left orthogonal to I₂ is generated by I₁, and hence C≅I₁⊗B there by projection to its bottom. Indeed (I₂,I₁) is a full exceptional pair: Hom*(I₁,I₂)=0 by the injective presentation 0→I₂→I₁^d→I₀→0 and the evaluation isomorphism Hom(I₁,I₁^d)→Hom(I₁,I₀). This sequence also shows the two objects generate both standard injectives. The identification of C with I₁⊗B uses the canonical adjunction from bottom evaluation to the coinduced module.

For Z=τU_j, Serre duality gives Ext¹_K(U,Z)=D(H e_j). The cone of the first arrow of the composite is D(H e_j)⊗ᴸ_H X[−1]. For two composable maps A→M→N, when the second has fiber F, the composite is an isomorphism exactly when the natural F→cone(A→M) is an isomorphism. Here the fiber is RHom_K(C,τU_j). Dualize this last comparison and shift using τU_j[1]=S_K U_j. The resulting map is

    V e_j → RHom_K(U_j,P) → RHom_K(U_j,C).

For the identification, apply the functor (−)⊗ᴸ_H U to a map e_j H→V for the first arrow. Pairing its composite with a map P→τU_j[1] uses precisely projection of RHom_K(U,τU_j)[1] to D(H e_j) by the Serre trace; restriction along P→C gives the second arrow. This checks both natural maps. Taken over all j and using C≅I₁⊗B, the comparison is therefore the map V→DY⊗B. It sends f:X→H in a projective model to the functional y↦λ_B(yf), where y:H→Y and λ_B:T→B is projection to the bottom cone. This formula extends term by term, so it identifies the actual map of complexes.

If the primitive tests all resolve internally, W→Hom_H(X,Y) is injective. A w annihilating all U_j would annihilate all top vectors reached in I₂ by the internal approximation, yet every nonzero w acts nontrivially on its trace-zero top. Let s be the total cohomology dimension of B, and a the total dimension of RHom_H(Y,Y). The comparisons give S_H X≅Y⊗DB. Serre duality for X then gives total cohomology dimension a·s for T, and full faithfulness of S_H gives as² for RHom_H(X,X). The injections on degree zero from W to T and from k to RHom_H(X,X), together with C≅I₁⊗B, give

    d+s = as,             1+ds = as².

Elimination gives s²=1. Thus B=k[−r] for r≥0. By the formula for the actual comparison, V→DY[−r] is the dual of the Serre-dual morphism of λ_B. This proves necessity of the two conditions.

Conversely take the two data above. The natural map C→I₁⊗k[−r] is an isomorphism on bottoms. On tops for r=0 write S=End_H(X). Then T=DS and the normal corresponds to an isomorphism, so under that identification W is the annihilator of the identity in DS. The top comparison is the perfect pairing between S/k and W. For r>0, Serre duality and the given morphism yield perfect pairings between Extⁱ_H(X,X) and Extʳ⁻ⁱ_H(X,Y) by composition with λ. Thus H⁰(P)=P₁ via e, Hʳ(P)=I₁ via the perfect pairing with W, and there is no other cohomology. In both cases C≅I₁[−r]. The remaining comparison V→DY[−r] is an isomorphism by the specified Serre-dual morphism. This proves sufficiency. For opposite modules duality identifies Ext*(DY,DX) over Hᵒᵖ with Ext*(X,Y) over H, taking arrows to their transposes. The Serre pairings are transported through this contravariant equivalence: S_{Hᵒᵖ}D identifies with D S_H⁻¹ on the perfect category. Thus the dual functional still corresponds to an isomorphism, now DX[r]→S_{Hᵒᵖ}(DY). This proves the symmetry assertion for the internal primitive tests.

## Following an incoming module around the cycle

Internal resolution of I₁ requires DY⊗ᴸ_H X→W* to be invertible, equivalently W→RHom_H(X,Y) is invertible. This property is symmetric. It is incompatible with internal resolution of all the primitive tests at a nonempty edge satisfying the perfectness hypotheses: the cone B would have to have total cohomology dimension both zero and one.

Suppose first every H is Iwanaga–Gorenstein and E has finite left regular dimension. If all primitive tests on every edge resolve internally, the opposite tests do too by the characterization. Otherwise, some primitive test sends an I₁ to the next edge. At any reached edge, either this incoming module sends an I₁ onward in its own resolution, or it resolves internally and some local primitive test sends one onward. At an empty edge any incoming module or local primitive test does send I₁ onward. Consequently every edge is reached. At least one edge must resolve its incoming I₁ internally, since otherwise an infinite walk produces recurring direct summands in a finite relative resolution. On the opposite every local Hom test is still perfect and this same edge still resolves I₁ internally. Thus every opposite primitive test terminates: its same-edge H-resolution is finite and all outgoing branches terminate by the time they reach that edge. This proves symmetric finiteness, also for the folded local case.

Finally assume there is an empty edge and finite left regular dimension without any hypothesis on H. The empty edge sends I₁ onward. At every nonempty edge reached, the degree-zero tests above force H to have finite left dimension. If any such H has infinite right dimension, we have the asserted smaller algebra. Otherwise they are all Iwanaga–Gorenstein as encountered, and the preceding incompatibility propagates reachability to every edge. The same proof gives finite opposite dimension for E. Each H is strictly smaller than E since its endomorphisms form the degree-zero part for just the chosen proper summands, while E contains in addition the idempotents on the regular summands.

The last argument can also start at any local primitive test which sends I₁ to another edge. Consequently, even on a cycle with no empty edge, a counterexample that is minimal in algebra dimension must resolve every primitive test internally in its finite orientation, and some nonempty H must have both regular dimensions infinite. Indeed any reached H already has finite left dimension, and an asymmetric H is smaller. If every H were Iwanaga–Gorenstein the first conclusion of the note would apply.

## A positive Serre shift at a rational ten-arrow edge

The case r=1 actually occurs with a nonprojective top. Start with the rational three-arrow Kronecker algebra A and its representation X of dimension vector (3,3), with arrow matrices I, diag(1,2,3), and the cyclic coordinate permutation. Work with QPA's right modules with row-vector action. Its endomorphisms commute with the diagonal and cycle and hence are scalars. Its vector is imaginary, so X is regular and S_A X=Y[1], Y=τX. Take W=Hom_A(X,Y). Serre duality and the Euler form give dim W=dim Ext¹_A(X,X)=10, and Ext¹_A(X,Y)=D End_A(X)=k. The trace on this last space corresponds to the identity on Y[1]. There are no higher extensions.

Regard a basis of W as ten arrow maps on the vector spaces at each individual vertex of A. This defines two ten-arrow representations U₁,U₂. One must check that their joint endomorphism algebra is the prescribed three-arrow algebra with its action on the vertex spaces. Over ℚ the vectors of U₁,U₂ are (3,15),(3,6), and the Hom dimensions in source-target order have rows (1,3),(0,1). The three original arrows give three independent maps U₁→U₂ by their independent matrices already on X. Thus together with the vertex identities they exhaust the endomorphisms. The two representations are absolutely indecomposable by their scalar endomorphism rings and are regular by their imaginary vectors. With conventional composition on U the resulting left action on X,Y is the original travel-order right path action, viewed over the opposite path algebra. The displayed Serre data therefore apply.

The finite Hom computation is verified-computationally for these specified rational matrices and was run with qpa-rust 0.2.1. It constructs the two representations from the QPA Auslander–Reiten translate and a rational Hom basis. To replay from the repository root, run

    uv run python tools/research_preflight.py --profile qpa
    uv run python experiments/gorenstein-symmetry-counterexample/verify_serre_at_a_kronecker_edge.py

Fold the two modules over the local Frobenius algebra with ten arrows and identity bilinear form. The resulting endomorphism algebra has dimension 227. The contributions are 12+3 from the regular and simple summands alone, 54+27 from their maps to or from the new summands, and 5+6·21 from maps between the proper summands. Every primitive test resolves internally on both orientations by the criterion above. Its relative projective dimension is at most two since H is hereditary and the last same-edge kernel is a sum of bottom simples. Thus both regular dimensions are at most four. Nevertheless I₁ fails to resolve internally on both sides, as the one-dimensional Ext¹_A(X,Y) survives. This demonstrates the distinction between resolving all intrinsic primitive tests and resolving an incoming module at the same edge.
