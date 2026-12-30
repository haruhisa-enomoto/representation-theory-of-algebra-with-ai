# A Cartan bound from finite torsionless type

Date: 2026-12-04T14:30:05+09:00
Agent: Codex (finite_excess, constructing agent)
Status: proved/agent, without independent audit or owner check

Let M be a finite self-orthogonal module over a finite-dimensional algebra A. Set L={}^⊥M (vanishing in positive degrees). Suppose its torsionless objects, those embedding in finite projectives, have finitely many indecomposable types. In the basis of the indecomposable A-projectives P_i put C_ij=dim_k Hom_A(P_i,P_j), the Hom-dimension Cartan matrix. Then

    |M| ≤ n(A) + dim_Q(ker C ∩ ker Cᵀ).

In particular every torsionless-finite algebra with nonsingular Cartan matrix satisfies the sharp bound on all self-orthogonal modules, including ones of infinite projective and injective dimension. For a nonsplit algebra it is the stated Hom-dimension matrix that enters the intersection, with its fixed division-algebra dimension factors. Invertibility itself is independent of these scalings.

Take the basic sum G of the torsionless indecomposables in L, which contains all ambient A-projectives. Write n=n(A), q=|G|−n, Γ=End_A(G), F=Hom_A(G,−) (right Γ-modules). The class L is resolving, and the kernel K of any epimorphism from a member of add G onto an object of L lies in add G. Indeed, it is in L by resolvingness and is torsionless since its source is. Every X∈L admits an epimorphic right add G-approximation, whose kernel therefore belongs to add G. The approximation sequence remains exact under F. In particular each FM_i has Γ-projective dimension at most one. First Ext between the FM_i vanishes because vertex approximation extensions map into ordinary first extensions of the M_i, as in thread Claim 48. Directly, a degree-one class is represented by FK_i→FM_j for the indicated presentation of FM_i; the corresponding map K_i→M_j extends to the middle A-module by Ext¹_A(M_i,M_j)=0. Full faithfulness of F (G is a generator) preserves indecomposable types. Bongartz completion thus gives linearly independent classes of the FM_i in the rational perfect Grothendieck group of Γ.

That group has basis [FZ] as Z ranges through the n+q indecomposable summands of G. Let b denote its Euler pairing, which on this basis is the matrix of ordinary dimensions dim Hom_A(Z,W). For a nonambient-projective Z in G take a morphism B→Z from add G presenting the radical of FZ, by taking a projective cover over Γ. It is epic as every ambient projective map to Z factors through it. Its kernel K belongs to add G. This gives a resolution 0→FK→FB→FZ→L_Z→0 of the simple top L_Z. Write ℓ_Z=[FZ]−[FB]+[FK]. For every perfect class x one has

    b(x,ℓ_Z) = x_Z dim_k End_Γ(L_Z),

by evaluation on projectives, the right side using the coordinate at Z. In particular these q vectors are independent. Each FM_i satisfies b(ℓ_Z,[FM_i])=0. Its full derived Hom from L_Z vanishes because applying Hom_A(−,M_i) to 0→K→B→Z→0 stays exact, since Z∈L.

Consider any v in the span of the ℓ_Z which induces the zero functional b(v,−). Testing against the ℓ_Z shows that v_Z=0 for every nonambient projective type, so v is supported on the n ambient projectives. Moreover b(P,v)=0 for each such ambient basis vector, since this already holds for each ℓ_Z. Also b(v,P)=0 by hypothesis. The restriction of b to the ambient coordinates is precisely C. Thus the kernel of the map v↦b(v,−) on the q-dimensional span of the ℓ_Z has dimension at most dim(ker C∩ker Cᵀ). The orthogonal space cut out by b(ℓ_Z,−)=0 consequently has dimension at most n+dim(ker C∩ker Cᵀ). It contains the independent FM_i and proves the result. The right almost split presentation here is also used in resolving-pic, 2026-11-18-094652-torsionless-finite-resolving-categories.md.

For the ordinary one-point extension of a representation-finite algebra B by a module U, torsionless finiteness holds by [the semisimple-block argument](2026-12-04-143005-vertex-restrictions-in-bipartite-diagrams.md). Its Cartan matrix is triangular by blocks; the common kernel consists of vectors supported on the old vertices in both kernels for B, with the extra orthogonality condition to the crossing Hom column or row. Thus positive one-point examples in arbitrary global dimension require a singular B with nonzero common left/right null vectors, not merely a singular B.
