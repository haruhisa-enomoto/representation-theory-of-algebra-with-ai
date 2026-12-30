# The all-field arithmetic simple has unbounded regular Ext

Date: 2026-12-05T11:39:28+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent.

Let k be any prescribed finite field. For the one-dimensional simple X in [the all-field arithmetic construction](2026-12-05-102356-a-simple-singular-presilting-object-over-every-finite-field.md), the groups Ext_A^j(X,A) are nonzero for infinitely many positive j. The same holds for its [simple injective representative](2026-12-05-110715-the-regular-ext-test-and-a-simple-injective-singular-representative.md). Thus neither simple nor any of its syzygies is an Auslander–Reiten counterexample. This conclusion applies to every finite lift that agrees on all objects and maps of the uncut chart used there. A different transfer required to agree only on the marked orbit is a different problem.

The obstruction can be tested entirely in degree zero on a finite chart target at each height. No identification of the finite left adjoint with the chart's restriction functor is required.

In the unpinned factor write W=W_n for the old bulk representation of Γ, in the convention of the outgoing traced frame M_n. Let I be induction along the index-ℓ endomorphism and R restriction, using the identification of Γ with its image. Then IW is the old component of M_(n+1). The restriction RIW decomposes, in Γ-modules, as

    RIW = W ⊕ D_n,        dim_k D_n = (ℓ−1) dim_k W > 0.

The copy W is the identity coset. Under the subgroup action the other cosets form an invariant complement. In the field model they are the powers with nonzero residues modulo ℓ, permuted by Frobenius, and multiplication by the restricted spatial generator preserves their sum. Dualizing the finite representation gives the same conclusion in the opposite convention. Finite-index induction is also right adjoint to restriction by the finite-coset identification with coinduction. Its counit RIW→W is the projection at the identity coset. Under this adjunction the map

    Hom_Γ(W,D_n) → Hom_Γ(IW,I D_n),       g ↦ Ig,

becomes precomposition with that projection. Every map in its image vanishes on D_n inside RIW. The other projection RIW→D_n restricts to its identity, so the displayed map is not onto, in degree zero. The proof does not require a normal subgroup or characters defined over k.

Now use the signed chart itself. Write N_n=M_n⊠L_n⊠L_n for either vertex of its marked arrow E_n, with L_n the two pinned factors. At the unpinned outgoing-root chart take the bare target (D_n,0). Maps from M_n to this target are exactly the old bulk maps from W_n to D_n: the root and the target of the structure-map comparison both vanish. On the full signed chart use the diagram with source vertex

    V_n = (D_n,0) ⊠ L_n ⊠ L_n

and zero target vertex. Call it Z_n. The signed arrow mapping complex from E_n to Z_n is just the mapping complex from its source N_n to V_n, again because the target vertex is zero. Each pinned factor has derived self-Hom k in degree zero, with identity transported to identity. Künneth consequently identifies the degree-zero comparison

    Hom(E_n,Z_n) → Hom(FE_n,FZ_n)

with the preceding non-surjective map of group representations. These are proper objects of the same uncut arithmetic chart. Restriction from the chart to its finite directed window is fully faithful, the one-sided finite lift agrees naturally with the forward functor on all chart modules, and the final embedding into the smooth ordinary base is fully faithful. Hence the comparison fails there as well.

If G denotes the true left adjoint of that finite F, an invertible counit GFE_n→E_n would give the comparison isomorphism for every target. Its failure on Z_n proves that this finite counit is noninvertible at every height. The [regular Ext criterion](2026-12-05-110715-the-regular-ext-test-and-a-simple-injective-singular-representative.md) now gives the unbounded positive regular Ext on the ordinary algebra. The degree shifts in its bar calculation ensure that deficiencies at arbitrarily large heights cannot accumulate only in a fixed low Ext group. The one-point formula in the same note passes unboundedness to the injective simple. Dimension shift gives the assertion for every syzygy. More generally every bounded complex with nonzero singular image in thick(X) has unbounded regular Ext, by the thick-subcategory result of that note.

The positive ordinary self-Ext of X still vanishes in every degree, and its singular graded endomorphism algebra still has the two scalar lines in degrees zero and minus one. The argument here uses the uncut bulk target D_n. It does not exclude a localized chart that removes that target, a finite pointwise transfer which changes its image, or a proof of ARC over the field.

## The gaps in the positive regular Ext degrees

The nonzero positive degrees of the regular Ext in this construction have bounded gaps for each fixed algebra. On the other hand, by increasing the connective shift in the construction one can obtain arbitrarily long gaps, recurring at arbitrarily high degrees, while retaining a one-dimensional simple with zero positive self-Ext and the same singular graded endomorphisms.

Here the marked objects E_m over the ordinary smooth base B have cohomological amplitude in a single interval independent of m. On the directed window their proper representations have vertex evaluations obtained by fixed cochain shifts from ordinary modules, in a fixed finite number of vertex layers. Their total dimensions may grow, but these shifts do not. Passing through the finite sequence of admissible embeddings and compact changes of generator preserves a uniform cohomological bound: each new generator has a fixed finite construction from the old vertex generators, and evaluation on it is obtained by finitely many shifted cones and retracts. The finite functors F and G on the ordinary B also have bounded amplitude on these objects. Their kernels are bounded projective bimodule complexes. It follows that C_m=cone(GFE_m→E_m) has uniformly bounded amplitude. As B has finite global dimension, RHom_B(C_m,B) is supported in a fixed interval [a,b] independent of m. Its cohomology is nonzero for every m by the test above. The same amplitude reasoning applies to the alternative [three-tree orbit](2026-12-05-090515-one-finite-functor-translates-orthogonal-presilting-complexes-over-f13.md).

Write t for the freely chosen connective shift in the marking functor iFπ[t]. For m≥1 the old-projective part of bar weight m is exactly

    RHom_B(C_m,B)[−1−m(t+1)].

Indeed L^m X=iE_m[1+mt] and L(iB)=iFB[t]. The scalar-projective part at these weights vanishes by orthogonality. Thus each interval [1+(t+1)m+a,1+(t+1)m+b] contains a nonzero regular Ext group, and above the finitely many degrees from weight zero and the unpaired initial term there are no other degrees. Shortening to an ordinary algebra preserves this positive-degree support: at each step the new w-column contributes DX[d−1] with d≥1, supported in nonpositive degrees, and the triangle for the new W-column consequently identifies its positive cohomology with the old regular column. For fixed t the intervals are equally spaced and have bounded width, proving bounded gaps. The numbers a,b depend on the original finite functor and marks, independently of t. Choosing t+1 greater than b−a+1 therefore allows gaps of any prescribed length between all sufficiently high consecutive weight intervals.

## The first nonzero regular extension can be prescribed

For every finite field k and every integer r≥1, there is an ordinary finite-dimensional k-algebra Aᵣ and a one-dimensional **injective simple** Sᵣ of infinite projective dimension with the following properties:

* Extⁱ(Sᵣ,Sᵣ)=0 for every i>0. Its singular graded endomorphism algebra has just the two scalar lines in degrees 0 and −1.
* Extⁱ(Sᵣ,Aᵣ)=0 for 0≤i<r, and Extʳ(Sᵣ,Aᵣ)≠0. Regular Ext is nonzero in arbitrarily large degrees.

Take as S₀ the original shortened all-field simple over A₀=B, choosing a positive-depth model as in [the last shortening calculation](2026-12-05-113347-positive-regular-ext-for-the-injective-simple-and-finite-mutations.md). Then Hom_B(S₀,B)≠0, since S₀ maps into the projective summand coming from the last scalar vertex. Starting from it, take r successive ordinary one-point extensions by the current simple, and each time choose the newly added injective simple Sⱼ. Its projective cover pⱼ has kernel iSⱼ₋₁, where i denotes the old-vertex embedding. For any old projective P, there are natural identifications

    RHom_Aⱼ(Sⱼ,iP) ≃ RHom_Aⱼ₋₁(Sⱼ₋₁,P)[−1],
    RHom_Aⱼ(Sⱼ,pⱼ) ≃ fib(k → RHom_Aⱼ₋₁(Sⱼ₋₁,Sⱼ₋₁)) = 0.

The last map sends 1 to the identity. Every Sⱼ₋₁ is ordinary exceptional, and pⱼ together with the old regular module gives the new regular module. Iteration proves, as a complex of vector spaces,

    RHom_Aᵣ(Sᵣ,Aᵣ) ≃ RHom_B(S₀,B)[−r].

This proves both the exact first degree and the unboundedness. Since ΩSⱼ=iSⱼ₋₁ and i is fully faithful on singularity categories, the singular graded endomorphism algebra and infinite projective dimension are preserved at every step. In particular, for any prescribed finite N these simples pass every regular Ext test through degree N, as well as every positive self-Ext test, by taking r=N+1. The algebra and the simple depend on N.
