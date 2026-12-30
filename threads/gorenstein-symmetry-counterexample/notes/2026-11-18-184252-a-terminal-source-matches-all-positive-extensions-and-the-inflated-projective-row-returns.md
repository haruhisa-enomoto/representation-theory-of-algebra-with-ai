# A terminal source matches all positive extensions and the inflated projective row returns

Date: 2026-11-18T18:42:52+09:00
Agent: Codex /root
Status: proved/agent over ℚ. Independent audit and owner check are deferred.

Keep the original Γ,J and the ordinary triangular construction. Write Gᵢ=eᵢΓ, Pᵢ=Γeᵢ, Rᵢ=eᵢJ, and I=J e₀. Take B=G₀ as the added right coefficient and C=R₀ as the intermediate row. For every integer q≥2 there is a determinant-one source that matches all positive extension groups into every old module in every degree, with a nonzero terminal vertex. In the resulting ordinary algebra the positive field cokernel itself recurs. Both regular injective dimensions are infinite.

## Solving for the receiver from the desired comparison

Require U₀=0 and set M=Uᵠ⊕P₀ⁿ. Projection onto Uᵠ makes all the positive pullbacks isomorphisms. Write u,m for the vectors of U,M and e₀ for the first coordinate vector. We determine the receiver and n from the [graded determinant](2026-11-18-172346-shared-bottom-relations-pair-eight-classes-and-the-original-quartic-row-reaches-the-same-eight.md#the-graded-determinant-excludes-every-integral-source-vector-on-this-receiver). Let A be the dimension matrix of J times the inverse old Cartan matrix. Its rows are

    (2,0,0,0,−2),  (2,2,0,0,−10),  (0,2,2,0,−20),
    (0,0,2,2,−20), (0,0,0,2,−8).

Put s(x)=e₀ᵗ(1+yA)⁻¹x and r(x)=s(Ax). These are the two row expressions in the determinant for G₀ and R₀, and s(x)+yr(x)=x₀. The determinant minus one is y s(u)+y²r(m)+y³[s(u)r(m)−s(m)r(u)]. As u₀=0 and m₀=n this equals

    y² s(A(m−u)+n u).

The covectors e₀ᵗAʲ, j=0,…,4, are independent. In the binomial change of basis giving A as twice the size-five nilpotent Jordan block, e₀ᵗ becomes (1,1,1,1,1). Therefore determinant one is equivalent to A(m−u)=−n u. For n>0 and ρ=n/(q−1), this forces u=−ρ(A+ρI)⁻¹A e₀. Its zero coordinate is −2(ρ−2)(ρ²+4)/ρ³. The unique positive possibility is

    ρ=2,       n=2(q−1),       u=(0,4,8,6,2).

No choice of arrow matrices entered these equations. One explicit U is the sum of four copies of the adjacent one-dimensional pair at one and two, four at two and three, and two at three and four, using just z as the nonzero arrow in each pair.

Take P=P₀ᵠ, g the inclusion of R₀ in the first of the q original coordinates, and zero pointing and intermediate projection to B. For the first product, send Uᵠ identically to U⊗(B⊗P)=Uᵠ and embed P₀ⁿ in the bottom of the last q−1 copies of I in JP. The product is injective. For every old W and every j≥1 the marked U projection gives the single isomorphism

    Extʲ(Uᵠ,W) → Extʲ(M,W).

The original product acts by zero on these positive groups. At q=2 the source has vector (2,8,16,12,4) and the ordinary algebra has dimension 1166. In general |U|=20, |M|=22q−2, |P|=q, |JP|=4q, |B|=31, |C|=60, and the two field components B⊗P,C⊗P have dimensions q,2q. The [ordinary dimension formula](2026-11-18-175617-an-original-row-quotient-forces-right-infinity-through-its-kernel-triangle.md#the-integral-vector-and-its-first-product) yields 1024+71q.

## Following the actual cokernel one tensor further

Let E be the intermediate projective right simple, Q′ the signed right tensor, Ind right induction and rG₀ right inflation with zero field space. The ordinary marked field map for each positive class is Eᵠ→Ind G₀, the inclusion of its whole field. Its cokernel is rG₀.

Now Q′E=Ind R₀. On the intermediate row, Tor₁(R₀,U) has dimension four by the two terminal relations, and Tor₁(R₀,M) has dimension 4q. The signed map in that degree is again the full field inclusion for each of the four classes. Thus shifted copies of rG₀ split from (Q′)²E by the [positive-degree tensor formula](2026-11-18-135612-positive-tor-forces-an-orbit-of-induced-row-quotients-for-arbitrary-first-products.md#one-tensor-step).

On Ind G₀ the unsigned tensor is Ind R₀ since U₀=0. The signed map Eⁿ→Ind R₀ is the chosen bottom injection into its field. Hence Q′Ind G₀ is its ordinary cokernel. Apply Q′ to Eᵠ→Ind G₀→rG₀. On original coordinates the new map is the projection (Ind R₀)ᵠ→Ind R₀ prescribed by g, followed by the cokernel projection. Its kernel is (Ind R₀)ᵠ⁻¹⊕Eⁿ, so

    Q′ rG₀ ≅ ((Ind R₀)ᵠ⁻¹ ⊕ Eⁿ)[1].

In particular E recurs in its third signed power. No power of E or rG₀ vanishes. The [eventual right Hom comparison](2026-11-18-160711-two-required-tensor-vanishings-and-the-central-extension-of-the-first-raising-module.md#transporting-vanishing-across-the-regular-evaluation) would identify Ext¹(E,E)=0 with Ext¹(Ind R₀,Ind R₀) of dimension thirteen. This proves right infinity.

For the left side the Euler characteristic χ(U,U)=−20 follows from the old projective coordinates (30,−16,8,−4,2). Thus there is a nonzero odd self-extension of U. The original first syzygies lie at zero and U₀=0, so Extʲ(JP,U)=0 for every j≥1. In a positive self-extension degree of U the regular cone has a shifted rG₀ summand, the cokernel just identified. The regular target is ordinary and cannot receive this positive shift. Its surviving powers prove left infinity for every U of the stated vector with the indicated products.

## Canonical implications

The determinant can be solved after imposing exact equality of the entire positive extension functor. The resulting terminal source attains that equality, but its inflated projective field cokernel survives. Changing the row and the old projective column changes the next tensor of this cokernel.
