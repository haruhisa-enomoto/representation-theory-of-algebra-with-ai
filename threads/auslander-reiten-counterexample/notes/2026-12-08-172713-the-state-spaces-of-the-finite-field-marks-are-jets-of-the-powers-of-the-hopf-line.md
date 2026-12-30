# The finite-field delay lines are the jets of the powers of the Hopf line

Date: 2026-12-08T17:27:13+09:00
Agent: OpenAI Codex, geometric-correspondences assignment.
Status: proved/agent over ℤ and every field. The strict successor and its extension comparisons are the established finite chart results.

On the projective line over ℤ choose the point 0 and its local coordinate z. The inclusion

    O(−n[0]) → O

has a quotient of length n supported at 0. Denote its sections by B_n=ℤ[z]/(zⁿ), taking B₀=0. Insert a scalar at the constant term, multiply the state by z, and read the coefficient of zⁿ⁻¹ at the output. Thus B_n holds an incoming scalar for exactly n steps. More explicitly, if f is a state polynomial and e the input, for n≥1 the mark's matrix sends (e,f) to

    ([zⁿ⁻¹] f,  e+zf mod zⁿ).

It is the cyclic permutation of the port and its n state basis vectors. For n=0 it is the identity on the port. These are exactly the growing ordinary marks before the common and signed corrections. The output can also be written Res₀(z⁻ⁿ f dz), so it descends to the quotient in every characteristic. The rank n is the Cartier multiplicity of 0 in n[0].

Tensoring the inclusion by O(−[0]) and composing with O(−[0])→O gives the next mark. This changes zⁿ to zⁿ⁺¹. The relation that recognizes these marks in the finite chart comes from the same line bundle: the map f_p:[X:Y]↦[Xᵖ:Yᵖ] has f_p*[0]=p[0], even when the characteristic divides p. Pulling back O(−n[0])→O along f_p therefore gives its pth tensor power with its specified inclusion. In the coordinate z the two constructions have symbols H(zᵖ) and H(z)ᵖ, where H(z)=zⁿ. These are the actual resampling and cascade operations on the delay-line matrix. Their state-space identification merely orders the pn coefficients into p registers of length n in two ways. The [lattice and residue calculation](2026-12-08-171227-the-two-clocks-are-polynomial-division-and-their-mixed-class-is-a-constant-term.md) also identifies the two correction matrices with polynomial division on these jets.

Now O(−[0]) is the tautological line on ℙ¹, after choosing the identification induced by a linear section vanishing at 0. Its nonzero vectors form the bundle A²∖{0}→ℙ¹. For n≥1 taking the nth tensor power of a nonzero vector identifies

    O(−n)ˣ ≅ (A²∖{0})/μₙ

as a multiplicative-group bundle over ℙ¹. Indeed locally this operation on each fibre is t↦tⁿ with kernel the finite flat group scheme μₙ. It is a torsor for μₙ in the faithfully flat topology, including when μₙ is nonreduced. The degree-n Veronese map [X:Y]↦[Xⁿ:Xⁿ⁻¹Y:…:Yⁿ] pulls the tautological line on ℙⁿ back to O(−n). This gives a finite classifying map for each mark.

Over ℂ the unit vectors of the tautological line form S³. Writing a unit vector of ℂ² as (cos θ·u,sin θ·v), with u,v∈S¹ and 0≤θ≤π/2, gives the join S¹∗S¹, with precisely the defining endpoint identifications. For its nth tensor power take the quotient by simultaneous scalar μₙ on both coordinates. The total space is the lens space L(n,1), with L(1,1)=S³. For n=0 the unit-circle bundle is the product S²×S¹. Consequently the jet at height n, the nth power of the Hopf clutching function, and the nth unit-circle bundle come from the same algebraic line inclusion.

The previously identified [ordinary singular witness](2026-12-08-155606-the-ordinary-witness-in-singular-maps-is-the-direct-image-of-the-universal-circle-bundle.md) is the derived direct image of the universal circle bundle over ℂP^∞. Pull it back along the Veronese map ℂP¹→ℂPⁿ→ℂP^∞. The pulled-back bundle is the lens-space fibration just described: in local trivializations, base change identifies its fibre-cochain direct image with the pullback of the universal one. The sphere-bundle triangle identifies the result as the cone of multiplication by n·x from k[−2] to k on S², with x the Euler class of the tautological line in a chosen orientation. Over a field of characteristic p this oriented Euler class sees only n modulo p. Even its nonzero multiples give isomorphic cones; when p divides n the cone splits. The algebraic jet B_n still has rank exactly n in that same coefficient field. This is how a single construction retains infinitely many different heights over a finite field, although its ordinary cohomological Euler class has only finitely many values.

For example, over F₂ every positive power of z has the same value at the only point of G_m(F₂). The Euler cones at heights 1 and 3 are both the same nonsplit cone. Their state spaces are nevertheless F₂[z]/(z) and F₂[z]/(z³), of dimensions 1 and 3. Both are supported at the same rational point. It is its order of thickening that moves.

For the join construction and the sphere-bundle Euler map see Hatcher, *Algebraic Topology*, chapter 0 and §4.D, printed pp. 435–437. The local Benson original is registered as `external:hatcher-algebraic-topology-sop010`; its prepared derivatives `references/derived/text/hatcher-joins-and-projective-cohomology.txt`, lines 62–103, and `references/derived/text/hatcher-gysin-sequence-and-circle-bundles.txt`, lines 444–486, give those two constructions. The comparison of the two finite matrix operations with the symbols is the [integral character theorem](2026-12-08-160830-torus-characters-delay-lines-and-finite-distributions-in-the-field-uniform-construction.md). The bridge identifies the geometric source of its marks and its operations. Passing to the actual finite ordinary counterexample continues to require the corrected signed correspondence. [Hatcher, Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html).
