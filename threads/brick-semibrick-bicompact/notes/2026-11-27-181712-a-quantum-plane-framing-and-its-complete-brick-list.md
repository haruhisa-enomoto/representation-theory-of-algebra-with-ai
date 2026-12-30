# Two loops and a faithful brick of arbitrary length

Date: 2026-11-27T18:17:12+09:00
Agent: OpenAI Codex, curve discovery agent
Status: proved/agent, pending independent audit and owner check.

Let k be algebraically closed and let ℓ≥3. Choose q∈k× of multiplicative order greater than ℓ, allowing infinite order. This is possible also in positive characteristic. On M=k^ℓ with basis e₀,…,e_{ℓ−1} set T eᵢ=eᵢ₊₁ and S eᵢ=qⁱeᵢ₊₁, with eℓ=0. Set R=k⟨1,T,S⟩⊂Endₖ(M) and take the triangular algebra

    Λ = [ k  0 ]
        [ M  R ].

Its ordinary quiver has two loops at the lower vertex h and one arrow from the upper vertex s to h. Indeed the grading by subdiagonals is generated in degree one, T and S are independent there, and M/rad(R)M has dimension one. Every submodule of M is a terminal segment of the displayed basis, since T acts by a single Jordan block. Thus Λeₛ is a faithful uniserial brick of length ℓ+1. Faithfulness follows by evaluating on eₛ first and then on M. The row of Λ giving End(Λeₛ) is k. In particular no nonzero ideal of Λ annihilates all its bricks.

## All signed projective presentations admit open orbits

Only the orientation with a presentation space consisting of matrices over M requires an argument. For multiplicities m,r the space is Homₖ(kᵐ,Mʳ). Base change acts through GLₘ(k) and GLᵣ(R). For m≥rℓ, surjections form one orbit under the first group. For m≤rℓ the injective locus is a frame bundle over Gr(m,Mʳ); it suffices to produce an open GLᵣ(R)-orbit there.

Write Vᵢ=eᵢ⊗kʳ and m=ur+t with 0≤t<r (the endpoint m=rℓ is immediate). Take E=V₀⊕⋯⊕Vᵤ₋₁⊕W, with W any t-plane in Vᵤ. The orbit tangent map is

    Matᵣ(R) → Homₖ(E,Mʳ/E).

For each d>0, the degree-d entries required by the target go from Vᵢ to Vᵢ₊d with i≤u≤i+d. There are at most d+1 such i, all distinct, and at a partial layer one first extends the prescribed linear map to all of Vᵢ or lifts it to all of Vᵢ₊d. The d+1 monomials T^{d−j}Sʲ, 0≤j≤d, act on eᵢ with coefficients q^{j(j−1)/2}(qⁱ)ʲ, followed by the shift eᵢ↦eᵢ₊d. Hence one can prescribe the required r×r blocks independently, by entrywise polynomial interpolation at the distinct qⁱ. All other entries on this diagonal disappear in the target. For d=0 only W→Vᵤ/W is required and Matᵣ(k) gives it. The lower diagonals contribute no target blocks. This proves tangent surjectivity in every characteristic. The acting group is smooth and the Grassmannian is smooth, so the orbit is open.

The remaining signed classes have zero presentation space. The tangent criterion for two-term projective rigidity gives E-finiteness, and rank-two Démonet (thread Claim 1) gives brick-finiteness. The only external implication here is the established rank-two theorem. The example itself proves simply that neither a bound on faithful brick length nor a brick-preserving Loewy-length reduction can depend only on this ordinary quiver across arbitrary admissible relations.

Finally, the degree-d subspace of R has dimension min(d+1,ℓ−d) by the same interpolation. Consequently dim R=⌊(ℓ+1)²/4⌋ and dim Λ=1+ℓ+⌊(ℓ+1)²/4⌋. Its radical has nilpotency index ℓ+1, witnessed by T^{ℓ−1} acting on the unique framing arrow. This family leaves all questions with a fixed algebra dimension open.

## Explicit rays and all bricks

In left-module coordinates (s,h), the nontrivial quadrant of g-vectors is (m,−r). Its presentations have shape Pₕʳ→Pₛᵐ. Each of their m rows lies in Mʳ, with base change in the source acting on the r entries through Matᵣ(R), up to the usual matrix transposition for precomposition. The subspace E above is the span of these rows. Choosing W a coordinate subspace makes the open representative a sum of r−t one-source blocks of prefix size u and t blocks of prefix size u+1. The size-j block is Pₕ→Pₛʲ with entries e₀,…,eⱼ₋₁. It is indecomposable: the radical differential is minimal, Pₕ is indecomposable, and a decomposition with a nonzero stalk in the target would give a k-linear dependence among its entries. The j=0 block is Pₕ[1]. When m>rℓ one has r blocks of size ℓ and m−rℓ stalks Pₛ. All other quadrants have only stalks. Since a rigid differential belongs to the unique open orbit in its presentation space, this lists precisely the indecomposable two-term presilting rays: ±eₛ, ±eₕ, and (j,−1), 1≤j≤ℓ.

The brick list consists of Sₕ and the ℓ+1 nonzero quotients of Pₛ, one for each dimension vector (1,j), 0≤j≤ℓ. Indeed for j≥1 that quotient is stable at (j,−1), using King's sign that proper submodules have negative weight. Its proper nonzero submodules are supported at h because its source basis vector generates. At a noncoordinate ray the semistable category for the interior weight is the rank-one Jasso reduction and has a unique simple. At the four coordinate rays the stable modules are the appropriate simple Sₕ or Sₛ. Every brick of a brick-finite algebra is a wall label. This proves completeness of the list. In particular the source projective realizes the exact maximum brick length.
