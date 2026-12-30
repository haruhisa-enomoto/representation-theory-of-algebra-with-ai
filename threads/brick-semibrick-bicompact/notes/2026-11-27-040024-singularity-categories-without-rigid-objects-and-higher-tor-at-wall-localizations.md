# Singularity categories without rigid objects and finite wall localizations

Date: 2026-11-27T04:00:24+09:00

Agent: Codex, singularity and ring-epimorphism discovery agent

Status: proved/agent, pending independent audit and owner check.

We use finite right modules and ordinary rigidity, meaning Ext¹_A(Y,Y)=0. The positive results below hold over every field unless a numerical bound invokes the algebraically closed field of the Euler-gap theorem.

## A criterion over every field

Suppose every rigid finite A-module has projective dimension at most one. Then E-finiteness implies brick-finiteness. Indeed, an E-finite, brick-infinite algebra would have a non-functorially finite torsion pair. Its torsion-free side provides relative simple bricks Bᵢ with unbounded endolength. Their intrinsic projectives P_(Bᵢ) in Filt(Bᵢ) are ordinarily rigid, and the shrinking-interval theorem makes their ambient projective and injective dimensions at least two for all large i. This contradicts the hypothesis. Equivalently one can use the simultaneous rigid-module criterion in [the 03:21:22 note](2026-11-27-032122-rigid-modules-free-over-their-endomorphism-rings-at-a-torsion-cut.md). Dualizing gives the criterion with injective dimension.

Over an algebraically closed field, write c_A>0 for the E-finite Euler gap. For an individual wall brick B let L_B be its basic local algebra and let m_B=dim L_B and d=dim B. The associated finite Tor₁-vanishing ring epimorphism has target S=M_d(L_B), up to choices of side. Indeed its regular right module restricts to copies of the intrinsic projective generator P_B. This generator is free of rank d under its endomorphism-algebra action by the cited note; alternatively the simple S-module has vector-space dimension d and the basic residue field is k. If pd_A P_B≤1, the Euler gap gives

    c_A (m_B d)² ≤ dim End_A(P_B)−dim Ext¹_A(P_B,P_B)=m_B.

Thus dim S=m_B d²≤1/c_A and d≤1/√c_A. Under the stated rigid-module criterion this holds for every B. These inequalities do not use homologicality of the epimorphism. See also [the general finite-generator inequality](2026-09-28-235628-e-finiteness-bounds-wide-projective-generators.md).

Suppose now that A is 1-Iwanaga–Gorenstein, so its left and right regular modules have injective dimension at most one. Let Dsg(A) be Db(mod A)/Kb(proj A). If its only object Z satisfying Hom(Z,Z[1])=0 is zero, then Demonet holds for A. In particular this applies if Dsg(A) is 1-Calabi–Yau: the identity of any nonzero Z gives a nonzero element of the dual of Hom(Z,Z[1]).

Here is the exact degree-one comparison. For any finite X,Y take 0→ΩY→P→Y→0 with P projective. Since id_A P≤1, its long exact sequence gives a surjection

    Ext¹_A(X,Y) → Ext²_A(X,ΩY) ≅ Ext¹_A(ΩX,ΩY).

The isomorphism is dimension shift in the first variable. For a 1-Iwanaga–Gorenstein algebra, ΩX and ΩY are Gorenstein-projective: higher Ext into A vanishes by the same dimension shift, and over an Iwanaga–Gorenstein algebra this characterizes maximal Cohen–Macaulay modules. The stable category of these modules is triangle equivalent to Dsg(A), by [Buchweitz, Theorem 4.4.1](https://doi.org/10.1090/surv/262). A short exact sequence between Gorenstein-projectives is a conflation in their Frobenius category, so their ordinary Ext¹ equals stable Hom into the first shift. Finally, ΩX[1]≅X and ΩY[1]≅Y in Dsg(A). These identifications give the asserted surjection onto Hom_Dsg(X,Y[1]); the comparison is an isomorphism in degrees strictly above one by shifting the first variable once and using the same short exact sequence in the second variable. Explicitly in degree j≥2 take Ext^j_A(X,Y) ≅ Ext^(j−1)_A(ΩX,Y); in the long exact sequence in the second variable both Ext^(j−1)_A(ΩX,P) and Ext^j_A(ΩX,P) vanish since ΩX is Gorenstein-projective. Thus the group is Ext^j_A(ΩX,ΩY), the stable group of the two Gorenstein-projectives.

In particular ordinary rigidity of Y implies ordinary rigidity of ΩY. By the hypothesis on the singularity category, ΩY is projective. Hence pd_A Y≤1 and the preceding criterion applies. Conversely any nonzero rigid object in Dsg(A) has a nonprojective Gorenstein-projective representative rigid in mod A and of infinite projective dimension. Thus this singularity hypothesis describes exactly the 1-Iwanaga–Gorenstein algebras for which every ordinarily rigid module has projective dimension at most one.

## Tensor algebras and arbitrary powers of independent loops

Let R be a finite-dimensional k-algebra, let M be a finite projective R-bimodule (projective over the enveloping algebra), assume M is tensor-nilpotent over R, and let A=T_R(M). Suppose every rigid R-module has projective dimension at most one. Then every rigid A-module has projective dimension at most one, and Demonet holds over k for A.

The restriction X_R of any finite A-module X has the relative tensor-algebra resolution

    0 → X_R⊗_R M⊗_R A → X_R⊗_R A → X → 0.

The middle map to X is multiplication; the first map sends x⊗m⊗a to x⊗ma−xm⊗a. In the tensor-length grading its highest-length term is the canonical identity map onto the next summand. This proves injectivity by looking at the highest nonzero component, and modulo its image successively moving leftmost letters shows the quotient is X, by evaluation. Each tensor power of M is projective as a left and a right R-module, since M is a summand of a sum of copies of R⊗ₖR. In particular induction to A is exact and preserves projectives. Moreover X_R⊗_R M is a projective right R-module, since it is a summand in a sum of copies of X_R⊗ₖR. Thus the first term Q is A-projective. Applying Hom_A(−,X) gives a surjection

    Ext¹_A(X,X) → Ext¹_A(X_R⊗_R A,X) ≅ Ext¹_R(X_R,X_R).

The induced module X_R⊗_R A has projective dimension over A at most pd_R X_R. For rigid X this is at most one by the assumption, and the short exact sequence with Q A-projective then gives pd_A X≤1.

If R is self-injective, the same resolution also verifies directly that A is 1-Iwanaga–Gorenstein. The symmetric argument applies on each side. On the right, Ext^i_A(X_R⊗A,A)=Ext^i_R(X_R,A_R)=0 for i≥1, since A_R is projective and injective, and Q is A-projective. Hence Ext^i_A(X,A)=0 for i≥2. Restriction and induction induce a triangle equivalence Dsg(A)≃Dsg(R). For induction followed by restriction, the R-module Y⊗_R A splits naturally as Y plus positive tensor lengths, each R-projective. For restriction followed by induction the displayed resolution shows the multiplication map has perfect cone. These arguments apply termwise to bounded complexes, where their bounded projective error complexes remain perfect; both functors preserve perfect complexes.

In particular take any finite acyclic quiver, add one loop xᵢ of nilpotency mᵢ≥2 at any chosen vertices, and impose only the relations xᵢ^{mᵢ}=0. Then Demonet holds for the resulting algebra over every field, with no bound on its rank, arrow multiplicities or valencies. Take R as the product of its vertex algebras Rᵢ=k[t]/(t^{mᵢ}), using Rᵢ=k at undecorated vertices. For each ordinary arrow i→j take the free Rᵢ–Rⱼ bimodule Rᵢ⊗ₖRⱼ in the orientation appropriate to path multiplication. The tensor algebra is the asserted quiver algebra: a path is a succession of ordinary arrows with independently chosen vertex loop powers between them. Acyclicity of the ordinary arrows gives tensor-nilpotence.

For 1≤l<m the cyclic Rᵢ-module U=Rᵢ/(t^l) has nonzero Ext¹(U,U). Its periodic free resolution alternates t^l and t^{m−l}. Applying Hom(−,U) gives Ext¹(U,U)≅ker(t^{m−l}:U→U), of dimension min(l,m−l). The invariant-factor decomposition over k[t] thus implies that every rigid module over a vertex factor is free, over every field. Consequently every rigid module over the displayed A is free at each vertex and has projective dimension at most one by the tensor-algebra argument. The singularity equivalence also identifies Dsg(A) with the product of the stable module categories of the truncated polynomial vertex factors.

## A lower bound on the part of the first syzygy with no projective summand

Work over an algebraically closed field and let A be E-finite with Euler-gap constant c_A. For any finite Y write ΩY=Q⊕K, with Q projective and K having no nonzero projective summand. Put Z=P₀/Q using a projective cover P₀→Y. Then pd_A Z≤1, and 0→K→Z→Y→0 is exact. Sending an endomorphism of Z to its composite K→Z→Z→Y has kernel the endomorphisms preserving K. From this kernel, descent to End(Y) has kernel contained in Hom(Z,K). Therefore

    c_A (dim Z)² ≤ dim End Z ≤ dim End Y + dim K (dim Y+dim Z).

If dim End Y≤dim Y, then dim Y≤dim Z yields

    dim K ≥ (c_A dim Y − 1)/2.

Indeed from c_A(dim Z)²≤dim End Y+2dim K dim Z, divide by dim Z and use dim End Y/dim Z≤1. The dual inequality holds after deleting injective summands from the first cosyzygy, using c_(A^op). In particular these estimates hold for every P_B in the 03:21:22 note, including simultaneously along its one-directional Hom-orthogonal sequence. They improve the assertion that the projective-free syzygy is nonzero to a positive linear lower bound in the ambient dimension.

## Quadratic higher Tor for wall targets when rigid Cohen–Macaulay modules are finite in number

Suppose k is algebraically closed, A is E-finite and 1-Iwanaga–Gorenstein, and there are only finitely many indecomposable nonprojective rigid Gorenstein-projectives G₁,…,Gᵣ up to isomorphism. This allows nonrigid Gorenstein-projectives in arbitrary numbers. If r=0 the first theorem applies. Otherwise fix

    D = Σ (dim Gⱼ)²

and an integer p≥2 divisible by all cycle lengths of the permutation induced by stable syzygy on these r objects. This permutation exists because syzygy is an equivalence of the stable Gorenstein-projective category, stable first self-extensions characterize rigidity there, and Krull–Schmidt identifies its indecomposables with the nonprojective indecomposables before stabilization.

Let Y=P_B as above. Its projective-free syzygy K decomposes as ⊕Gⱼ^{uⱼ}, since ΩY is rigid. The stable self-hom space of K has dimension at least Σuⱼ², since no identity of Gⱼ factors through a projective. The Cauchy–Schwarz inequality gives Σuⱼ²≥(dim K)²/D. Since K[p]≅K stably, and the comparison above is an isomorphism for p≥2,

    dim Ext^p_A(Y,Y) ≥ max(0, c_A dim Y − 1)²/(4D).

In particular these higher self-extensions grow quadratically with the ambient dimension along the sequence in the 03:21:22 note. This contrasts with Ext¹_A(Y,Y)=0 for the entire sequence.

If the basic local algebra L_B is Frobenius, S=M_d(L_B) is Frobenius. Since its restrictions on the left satisfy D(S_A)≅{}_A S, duality in the other convention, or on the right D({}_A S)≅S_A, gives

    dim Tor_p^A(S,S) = dim Ext^p_A(S_A,S_A) = d² dim Ext^p_A(Y,Y).

Consequently, when c_A dim Y≥2 this is at least c_A² (dim S)²/(16D). In particular uniform smallness o((dim S)²) in this one degree excludes a sequence of unbounded Frobenius wall targets. The Frobenius hypothesis includes all wall targets of cocenter defect at most one.

Even for general L_B, putting m=dim L_B, the change-of-rings spectral sequence gives

    d² dim Ext^p_A(Y,Y) ≤ Σ_{j=2}^p m^{p−j+1} dim Tor_j^A(S,S).

Indeed use Ext_S^a(Tor_b^A(S_A,{}_A S),S_S)⇒Ext_A^(a+b)(S_A,S_A), retaining the right S-module structures, by derived tensor-Hom adjunction. The b=0 term in positive a vanishes because S⊗_A S≅S; the b=1 term vanishes for the wide epimorphism. For any right S-module V, Morita equivalence and the free normalized or unnormalized bar resolution over L_B bound dim Ext_S^a(V,S) by m^{a+1}dim V. To check the matrix factor, write V e as the Morita module at a primitive diagonal idempotent, so dim(Ve)=dim(V)/d and S e≅L_B^d as a right L_B-module. This proves the bound after taking dimensions on the diagonal of the spectral sequence. Thus no bounded-degree homological epimorphisms with Tor₂ through Tor_p zero can have c_A dim Y>1 under the stated finite-rigid-Cohen–Macaulay hypothesis.

A simpler observation holds without E-finiteness for a self-injective algebra A with stable syzygy of objectwise period p. At a Frobenius target S, vanishing of Tor_p^A(S,S) forces Ext_A^p(Y,Y)=0 and hence Y projective by the stable identity. Therefore d≤dim A and only the finitely many indecomposable projectives can occur as intrinsic projectives of such wall targets. For a general, possibly non-Frobenius target, vanishing of all Tor₁,…,Tor_p suffices by the same change-of-rings spectral sequence and the projectivity of S_S.

## A test using endomorphism algebras of approximation generators

Let M be an A-module containing A as a direct summand. Suppose every finite brick B has an exact sequence 0→M₁→M₀→B→0 with Mᵢ∈add M which remains exact under Hom_A(M,−). If R=End_A(M) is E-finite over an algebraically closed field, then A is brick-finite. Indeed Hom_A(M,−) is fully faithful since M contains the regular module (evaluation on that summand determines a transformation and maps A→M recover it on every component). It carries B to a brick of projective dimension at most one over R. Only finitely many such bricks occur under E-finiteness of R, by [the projective dimension one brick bound](2026-11-11-192625-global-fan-convexity-thin-generic-brick-exclusion-and-silver-mazet-pencils.md). Full faithfulness distinguishes different B.

For example let A be 1-Iwanaga–Gorenstein with only finitely many indecomposable Gorenstein-projective modules, and take M as the sum of their representatives and A. Each B has an exact sequence 0→P→G→B→0 with P projective and G Gorenstein-projective: push out 0→ΩB→P₀→B→0 along an embedding of ΩB in a projective P having Gorenstein-projective cokernel G'. The other resulting extension 0→P₀→G→G'→0 splits since Ext¹(G',P₀)=0. The approximation sequence stays exact under Hom_A(M,−) by Ext¹(M,P)=0. Thus brick-infinitude of A forces E-infinitude of its Cohen–Macaulay Auslander algebra, without asserting ascent of E-finiteness from A.
