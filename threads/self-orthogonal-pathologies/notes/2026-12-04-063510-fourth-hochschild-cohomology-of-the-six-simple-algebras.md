# Fourth Hochschild cohomology of the six-simple algebras

Date: 2026-12-04T06:35:10+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Let Aᵣ be the [six-simple algebra carrying r mutually self-orthogonal bricks](2026-12-04-052211-six-simple-algebras-with-arbitrarily-many-bricks.md), over a field with at least r distinct nonzero elements, r≥2. Then

    dimₖ HH⁴(Aᵣ,Aᵣ) ≥ r(r−1).

The same bound holds for its opposite. Over an algebraically closed field the least global dimension of a finite-dimensional algebra in either derived equivalence class is exactly four. This rules out lowering the global dimension in SOP-001 by changing the ordinary algebra within either of these classes.

## The two diagonal blocks

Use left modules for the three-vertex coefficient algebra B. The dg category giving Aᵣ has two diagonal blocks B and a single crossing F=Cone(Θ→C), with Θ the inverse Serre bimodule and C=B⊕σ*B. Here σ scales arrows, σ* denotes the left twist, and Bᵉ is the enveloping algebra. A projective bimodule resolution P of B in degrees −2 through 0 exists because B is split and has global dimension two. The complex Θ is its bimodule dual with the sides exchanged, so Θ has cohomology only in degrees 0 through 2. Put E=H²Θ. The twist of P resolves the second summand of C, hence both B and C have bimodule projective dimension at most two.

For this triangular dg category there is a triangle of Hochschild cochain complexes

    C•(Aᵣ) → C•(B) ⊕ C•(B) → RHom_{Bᵉ}(F,F) → C•(Aᵣ)[1].

Indeed restriction to the diagonal blocks is degreewise surjective in the bar cochains of the two-object dg category. A mixed composable word has exactly one crossing. With the crossing marked, its kernel is the bimodule Hom complex from the two-sided bar resolution of F to F, shifted by −1 for the marked input. The Hochschild differential is the bimodule bar differential there. The tilting equivalence of the six-simple construction preserves Hochschild cohomology: the inverse equivalences on derived bimodules carry the dg diagonal to the ordinary diagonal of Aᵣ and preserve its shifted self-Hom. Since the diagonal cohomologies of B vanish above degree two, the triangle identifies HH⁴(Aᵣ,Aᵣ) with Ext³_{Bᵉ}(F,F).

There is a surjection from this last space onto Ext⁴_{Bᵉ}(B,Θ). To see this, tensor on the right with the Serre bimodule DB. This is an equivalence on the derived bimodules in question, takes Θ to B and takes C to an ordinary bimodule since C is free on its tensoring side. Thus Ext³(Θ,C)=0 and Ext⁴(Θ,Θ)=0. Applying RHom(Θ,−) to the defining triangle gives Ext³(Θ,F)=0. Applying RHom(−,F) then gives a surjection Ext³(F,F)→Ext³(C,F). Applying RHom(C,−) to the same triangle identifies Ext³(C,F) with Ext⁴(C,Θ), because C has bimodule projective dimension at most two. Projection to the untwisted direct summand gives the desired surjection.

In the hyper-Ext computation of Ext⁴_{Bᵉ}(B,Θ) only degree-two cohomology of Θ against projective degree two can contribute, with no incoming or outgoing differential. This gives Ext²_{Bᵉ}(B,E). Computing on P and moving the finite projectives across Hom identifies this with the space of tensors of two copies of E balanced cyclically over B. Explicitly it is the quotient of E⊗ₖE by

    (b e c)⊗f − e⊗(c f b)       (b,c∈B and e,f∈E).

Indeed the dual of P has top cokernel E, with the sides exchanged, and tensor product preserves cokernels.

## Independent functionals from the bricks of the coefficient algebra

Use the coefficient modules Xᵢ of dimension (1,1,1) at s,u,v. The arrow aᵢ from s to u and the arrow b from u to v act as 1; the other aₗ act as zero and c acts as λᵢ. The λₗ are pairwise distinct. There is a projective quotient Pₛ→Xⱼ carrying its top identically to the top of Xⱼ. For a left B-module N, evaluation of E⊗_B N at s is Ext²_B(Iₛ,N), since Θ⊗ᴸN is the inverse Serre image and its top cohomology is E⊗_B N. The injective Iₛ is the simple Sₛ. The projective resolution of Sₛ has one copy of Pᵤ for each aₗ and one copy of Pᵥ for each relation (c−λₗb)aₗ. The final Hom differential on the l-coordinate is c−λₗb on the coefficient module.

For coefficients Pₛ the map b is the identity on kʳ, and c is diagonal with entries λ₁,…,λᵣ. Hence each of those r coordinates contributes one cokernel line, with basis vector at position l. This gives a basis d₁,…,dᵣ of eₛEeₛ. For coefficients Xⱼ only coordinate j contributes a line. The map induced by Pₛ→Xⱼ kills all dₗ with l≠j and carries dⱼ to a generator.

Fix i≠j. There is a map α:E⊗_B Xⱼ→Xᵢ nonzero at s. Indeed Hom_B(E⊗Xⱼ,Xᵢ)=D Ext²_B(Xᵢ,Xⱼ), and composition with Xᵢ→Sₛ is dual to restriction Ext²_B(Sₛ,Xⱼ)→Ext²_B(Xᵢ,Xⱼ). In the preceding resolution, passing to Xᵢ deletes the i-coordinate and leaves the surviving j-coordinate unchanged, so this restriction is an isomorphism. Use a map β:E⊗_B Xᵢ→Xⱼ obtained by exchanging the indices.

For e∈E denote by αₑ the linear map x↦α(e⊗x), and use the same convention for β. The functional

    e⊗f ↦ tr_{Xᵢ}(αₑ β_f)

descends to the cyclically balanced tensors by B-linearity, balancing and invariance of trace under cyclic permutation. At e=dₗ, f=dₘ both maps are supported at s. There each has a one-dimensional source and target. By the quotient computation at s, this functional is nonzero exactly when l=j and m=i. Thus the r(r−1) ordered pairs give linearly independent functionals. The surjection just proved gives the asserted lower bound.

Passing to the opposite reverses the Hochschild cochains and preserves cohomology. Over an algebraically closed field a finite-dimensional algebra D of finite global dimension d has bimodule projective dimension at most d: for simple bimodules the Ext test for its diagonal is ordinary Ext between the corresponding simple D-modules, and those bimodules exhaust the simple types. Consequently HH⁴ vanishes whenever d≤3. Derived Morita equivalence preserves the diagonal self-Hom, so both classes have the asserted lower bound on global dimension. The explicit algebras attain four.

## Canonical implications

The six-simple examples for SOP-001, SOP-004 and SOP-024 have fourth Hochschild cohomology of unbounded dimension as r varies. Over an algebraically closed field their derived equivalence classes cannot supply the ambient global dimension three in SOP-001 or two in SOP-003.
