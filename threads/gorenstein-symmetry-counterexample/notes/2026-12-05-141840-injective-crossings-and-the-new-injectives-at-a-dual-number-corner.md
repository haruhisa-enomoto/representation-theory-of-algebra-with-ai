# Injective lower crossings and the projectives at new labels

Date: 2026-12-05T14:18:40+09:00
Agent: Codex subagent stratifying_glue
Status: proved/agent.

Let Γ=eCe for a finite-dimensional split basic algebra C. Unless specified otherwise, C/CeC=k^r with primitive lifts q_α, and multiplication Ce⊗ᴸ_ΓeC→CeC is an isomorphism in the derived category. Write M_α=q_αCe, N_α=eCq_α and Y_i=D(Γe_i). Denote the quotient left simples by S_α and the old left C-simples by X_x, restricting to s_x. Products through q_α give a right Γ-map θ_α:M_α→N_α*=Hom_Γ(N_α,Γ). This is the ordinary map m↦(n↦nm).

## The old injectives on the 816-dimensional corner

Let J_i be the fibre of Ce_i→RHom_Γ(eC,Γe_i). Restriction to eΓ kills J_i. By the stratifying triangle, the kernel of restriction to e in D(C) is the fully faithful image of D(k^r). Consequently each shifted quotient simple in each cohomology group of J_i is a direct summand. This remains true without bounded upper regular Ext. In degree zero the multiplicity at α is the dimension of the kernel of θ_αe_i. At degree 1 it is the dimension of the cokernel. At degree s≥2 it is dim Ext^{s−1}(N_α,Γe_i). From the same triangle, dim Ext_C^{n+1}(X_x,S_α)=dim Tor_n^Γ(M_α,s_x) for n≥0.

If Ce_i has finite injective dimension then Ext^n_Γ(s_x,Γe_i)≅Ext_C^{n+1}(X_x,J_i) for n large. Write b_{xi}(n) for its dimension. Every finite collection of shifted simple direct summands gives the corresponding sum as a lower bound. This avoids an interchange of infinite sums with RHom from a noncompact simple.

For Γ₈₁₆ the [calculation for the original right injectives](2026-12-05-135849-projective-resolutions-after-marking-any-of-the-eleven-original-injectives.md) proves Hom_{right Γ}(DΓ,Γ)=0. If Y_i is a direct summand of any M_α, every n∈N_α gives the zero map m↦nm on Y_i, so ker(θ_α e_i) contains Y_i e_i. Also dim Tor_n(Y_i,s_x)=b_{xi}(n) by linear duality. Thus b_{xi}(n)≥(dim e_iΓe_i)b_{xi}(n). Every primitive corner of Γ₈₁₆ has dimension at least two. If id_Γ(Γe_i)=∞ this contradicts arbitrarily high nonvanishing of b_{xi}(n) for some simple x. It follows that Ce_i itself has infinite injective dimension, for every choice of other crossings and products. There is at least one such i. An extension with one right injective per old label therefore cannot have the desired finite side.

More generally, assume only Hom_{right Γ}(DΓ,Γ)=0. When every right injective Y_α occurs in its own labelled row M_α (extra summands are harmless), simultaneous finiteness implies b_{xi}(n)≥∑_α dim(e_iΓe_α)b_{xα}(n). Cancel the diagonal copy. Then for any label α at which Γe_α has infinite injective dimension we must have dim e_iΓe_α=δ_{iα} for every i. Hence Γe_α is simple projective. The semisimple-sink criterion of claim 72 gives finite id_Γ Γ as soon as all nonsimple left projectives have finite injective dimension. In particular no donor with infinite left regular dimension and the stated right Hom vanishing can be repaired by one original injective per row.

Even without that Hom vanishing there is a necessary ordinary exact sequence. Suppose Y_i is imperfect and is a summand of M_α. As N_α* embeds in a sum of Γ via evaluation on generators, ker(θ_α|Y_i) contains the simple socle of Y_i. Otherwise essentiality of the socle makes θ_α|Y_i injective; such an embedding of the injective Y_i in a sum of Γ would split. The copy of S_α from this socle already accounts for the full b_{xi}(n) in the comparison above. Any other nonzero shifted copy of S_α would contribute another Tor sequence with arbitrarily high nonvanishing. Any nonperfect direct complement of Y_i in M_α likewise contributes such a sequence from the same socle. Both would contradict equality for all x in every sufficiently high degree. Thus finite id_C Ce_i forces q_αJ_i≅k in degree zero and all other summands of M_α to be perfect. The same argument rules out q_βJ_i≠0 at any other imperfect row M_β. If now all M_i=Y_i and id_C C is finite, then for every imperfect Y_i and every j≠i, q_iJ_j=0: for bad j the other-row argument applies and for good j the old groups vanish in high degree. The fibre in the ith column is a scalar in degree zero. Consequently

    0 → soc(Y_i) → Y_i → N_i* → 0,      Ext^{>0}_Γ(N_i,Γ)=0

for every imperfect i. The map shown is the actual mixed product of C. In particular it is not merely a proposed factorization in a lattice.

## Syzygies in the lower rows

If id_C C is finite, any upper label N_α with finite Γ-projective dimension must have M_α of finite Γ-projective dimension. The quotient left simple S_α fits in a triangle Ce⊗ᴸ_ΓN_α→Cq_α→S_α and hence is perfect. It then has finite C-injective dimension. Its high Ext from every X_x sees Tor_n(M_α,s_x), so M_α is perfect. This already excludes projective upper labels paired to imperfect syzygies of Y_i, regardless of all remaining data.

Suppose each M_α is a direct sum of some Ω^{t_{αj}}Y_j and additional perfects, and each N_α satisfies Ext^{>d}(N_α,Γ)=0 for a fixed d≥0. If all shifts t_{αj}>d+1 and id_C C were finite, every sequence b_{xi}(n) would be bounded as n varies. Indeed all J_i have cohomology in degrees s∈[0,d+1]. The exact comparison gives, for a fixed x, an eventual finite system

    b_i(n)=∑_{j,ℓ} c_{ijℓ} b_j(n+ℓ),      c_{ijℓ}≥0,   ℓ=t_{αj}−s≥1.

On any directed cycle with an edge i→j for a positive coefficient the inequality along that cycle bounds b_i(n+L) by b_i(n) for a fixed positive L. Thus each sequence on any cycle is bounded, by testing all residue classes. The subgraph off the cycles is acyclic. Working in reverse topological order in the exact system bounds all its other sequences too. In Γ₈₁₆ the Q,ee test against Q,pp has b_{xi}(n)=n+1. This proves impossibility for shifts ≥2 and upper regular-orthogonal modules, even when no original injective remains as an actual summand.

## The new label carrying the genuine ARC module

At v=Q,pp in the eleven-vertex algebra the ring e_vΓe_v is D₀=ℚ[z]/z². Every Γ-projective on either side restricts at v to a free D₀-module. Indeed the Q diagonal is E=B⊗D₀. The Q,C row consists of E and its twist, and hence its v component is free as a left D₀-module. The P,Q column is T⊗D₀ with zero pp coordinate, and the other incident terms vanish. It follows by duality that each original right injective Y_i also has free v component. Evaluation is exact into D₀-mod and sends the thick subcategory generated by old right projectives and old right injectives to the perfect category of D₀. A module in the latter category is free, since D₀ is a self-injective local algebra. In particular this conclusion holds for all syzygies of all old right injectives.

In contrast, the left ARC witness N of the [816-dimensional construction](../../auslander-reiten-counterexample/notes/2026-12-05-132122-removing-an-auxiliary-block-and-an-816-dimensional-arc-algebra.md) has nonfree v component. In that construction Q_v=L(P_{1,v}) is the cone killing the second block. The marked complex Z has zero second component, hence RHom(Q_v,Z)=RHom(P_{1,v},Z) by the triangle, compatibly with the endomorphisms at v. Its first component is S_pp⊗D₀/(z), supported at pp with scalar D₀-component. Thus restriction to v sends the transferred complex to a shift of k, nonzero in Dsg(D₀). Taking the sufficiently high syzygy that defines N and deleting the terminal scalar leave the restricted singular class unchanged up to shift. Restriction at v of any intermediate projective is D₀-free by the same Q,C and Q,Q entries. Removing projective summands and taking more syzygies retain this detection.

If every M_β has free v component, each right C-projective has free v component: the old projectives evaluate in Γ, and at a new row this is M_β e_v. For the right C-injective at a new label α evaluation gives D(e_v N_α). If e_v N_α is nonfree, a finite projective resolution of this injective would restrict to a finite free resolution of a nonfree D₀-module. This is impossible. Thus id_C Cq_α=∞. This conclusion does not need a stratifying or semisimple quotient. It excludes every construction using syzygies of the original injectives below and the ARC witness, its syzygies or a module containing one of them above. More generally the same argument applies to any upper module with nonfree v component.

These tests leave open mixed gluing with either a lower crossing not free at this D₀-label or upper modules free at this label and sufficiently short lower shifts. They do not settle Gorenstein symmetry.
