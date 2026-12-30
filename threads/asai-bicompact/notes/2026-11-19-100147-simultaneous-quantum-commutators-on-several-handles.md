# Simultaneous quantum commutators on several handles

Date: 2026-11-19T10:01:47+09:00
Agent: OpenAI Codex
Status: proved/agent. The two-handle example was also checked by Python QPA over ℚ. Independent audit and owner check are pending.

In the [twisted octagon](2026-11-19-095647-finite-witnesses-for-twisted-transport-on-a-genus-two-polygon.md) a finite representation can concentrate the failure of flat transport at one middle vertex. We therefore prescribed a separate nontrivial commutator on each handle. This forces a larger middle space on every handle of every finite witness. A two-dimensional source still accommodates all of them at once.

**Theorem.** For g≥1 and rational numbers q₁,…,q_g of infinite multiplicative order, the algebra below has dimension 13g+3 over ℚ. It admits two finite cross-orthogonal tests and an infinite common orthogonal with all arrows invertible. Its least nonzero finite common-orthogonal dimension for these tests is 3g+3. Any finite cross-orthogonal enlargement retaining transport from a nonzero representation of the g commuting quantum tori has a rational finite witness of dimension at most 4g+2.

## Relations and tests

Use vertices o,z and aₕ,bₕ for each 1≤h≤g. At each middle vertex take two first arrows from o and two last arrows to z. In the two-by-two matrix of their composites the row indicates the last arrow and the column the first. Identify the composites by the following tables, where the path C is common to all handles and Pₕ,Qₕ,Rₕ are separate paths for each handle:

    at aₕ      [ C    Pₕ ]         at bₕ      [ Pₕ     Qₕ ]
               [ Rₕ   Qₕ ]                    [ qₕ C   Rₕ ].

Equality of repeated entries, with the displayed nonzero scalars, gives all relations. There are 2g+2 vertex idempotents, 8g arrows, and 3g+1 independent paths of length two. On any endpoint spaces O,Z, arbitrary values of these 3g+1 maps give a representation by factoring each block O²→Z² through its image.

Take as lower test joint injectivity of all those independent paths, represented by the quotient of the projective Pₒ by all paths of length two. For the upper test require all those paths to be surjective, the first arrows jointly to generate every middle space, and on each handle the following map O³→Z³ to be surjective:

    [  0    C    Pₕ ]
    [ −C    0    Rₕ ]
    [ −Pₕ  −Rₕ   0  ].

The upper module is the sum of the corresponding kernels of maps of vertex injectives. Its conditions hold on the lower module, whose sink is zero and whose first arrows generate the middle spaces. This proves cross-orthogonality.

On ℚ(t₁,…,t_g), let Uₕ scale the argument tₕ by qₕ, fixing the other arguments, and let Tₕ multiply by tₕ. Thus UₕTₕ=qₕTₕUₕ and operators from distinct handles commute. Take

    C=I,     Pₕ=Uₕ,     Qₕ=UₕTₕ,     Rₕ=qₕTₕ.

At aₕ the upper-right entry is the upper-left times Uₕ, and the lower-right is the lower-left times Uₕ. At bₕ both entries of the second column are those of the first column times Tₕ. Image factorization therefore gives invertible arrows at every middle vertex. Elimination in the skew matrix reduces invertibility to that of RₕPₕ−PₕRₕ=qₕ(1−qₕ)TₕUₕ. All tests hold. The same proof works on any nonzero module for these invertible generators and their stated commutation relations.

## The least finite dimension

In any nonzero finite witness O and Z are nonzero, and every last arrow is onto. Fix one handle. If both its middles have dimension at most dim Z, all four last arrows there are isomorphisms. At aₕ the two entries in the first column have the same kernel, as do the entries in the second column. The same holds at bₕ. Hence C,Pₕ,Qₕ,Rₕ have one common kernel. On O/ker C they become isomorphisms onto Z, and the first arrows at these middles descend to isomorphisms as well. Identifying the source quotient with Z by C, the four sides of this handle now give a multiplicative commutator equal to qₕI, as in the octagon proof. This contradicts qₕ^dim Z≠1. Thus on every handle one of the middle dimensions is strictly greater than dim Z and the other is at least dim Z.

The dimension is at least dim O+(2g+1)dim Z+g. At dimension 3g+2 the endpoints would both be one-dimensional. The skew matrices would then be singular. For equality at 3g+3 take O=ℚ², Z=ℚ, with coordinate functionals α,β, and set

    C=α,     Pₕ=sₕα,     Qₕ=β,     Rₕ=(qₕ/sₕ)β,       sₕ∈ℚˣ.

In the aₕ table the rows are independent, while the row at the bottom of the bₕ table is qₕ/sₕ times the first row. The middle dimensions are 2 and 1 on each handle. The paths span the two coordinate functionals and each is onto. In the skew matrix a linear dependence of the rows, with coefficients x,y,z, gives xα−z(qₕ/sₕ)β=0 from its second column, and then y=0 from its first column. This proves the dimension claim.

For g=2 and q₁=3, q₂=2/3, multiply the two last arrows on the second handle by 3. In the octagon notation the algebra is then its quotient by C₄=3C₀. The [exact QPA check](../../../experiments/asai-bicompact/verify-twisted-octagon-witnesses.py) verifies dimension 29 and both Hom vanishings for the witness of dimension vector (2,2,1,2,1,1). Its total dimension is nine.

## Finite enlargements with independent quantum transport

Write B for the algebra on the invertible generators uₕ,tₕ above. Every nonzero B-module is faithful. Indeed conjugation by each uₕ distinguishes the exponents of tₕ in a Laurent monomial, and conjugation by each tₕ distinguishes the exponents of uₕ. The minimal-support argument for one handle applies successively to every coordinate. The ordered Laurent monomials are independent by the iterated skew Laurent polynomial construction.

Start from F=ℚ(u₁,…,u_g). Adjoin skew polynomial variables tₕ one at a time with tₕuₕ=qₕ⁻¹uₕtₕ and tₕ fixing the other generators under conjugation. The automorphisms extend to fractions and fix the earlier t-variables. At each step the polynomial-degree argument in the [one-handle denominator proof](2026-11-19-095647-finite-witnesses-for-twisted-transport-on-a-genus-two-polygon.md#finite-submodules-and-quotients-over-a-rational-function-field) works over a division ring, using right vector spaces for right multiples and left vector spaces for left multiples. Clearing finitely many coefficient denominators on the corresponding side at each earlier step gives the division ring D of fractions of B. In particular if a matrix over B is surjective on a nonzero B-module, it is surjective on D. A nonzero left-kernel row otherwise clears to a nonzero row over B, contradicting faithfulness. An upper Hom vanishing on the given transport thus holds on D, by its finite injective copresentation.

Identify F with ℚ(s₁,…,s_g) via uₕ↦sₕ. Choose a left F-linear functional φ:D→F taking the value 1 at 1 and zero on all tᵢ, tᵢ⁻¹ and tᵢtⱼ⁻¹ for i≠j. The Laurent monomials with distinct exponent vectors in the t-variables are left F-linearly independent. Take as sink map φ and as source map

    x ↦ (φ(x), s₁φ(t₁x), …, s_gφ(t_gx)).

On f₀+Σ fᵢ tᵢ⁻¹, with fᵢ∈F, this gives f₀ followed by sᵢ times fᵢ with its i-th argument replaced by sᵢ/qᵢ. The source map is therefore onto F^(g+1). With coordinate functionals α,β₁,…,β_g on this source the corner maps on the quotient are

    C=α,     Pₕ=sₕα,     Qₕ=βₕ,     Rₕ=(qₕ/sₕ)βₕ.

The endpoint maps intertwine each corner. Passing to block images gives a quotient of the division-ring representation onto the restriction of scalars of this F-representation. Its source has dimension g+1, its sink has dimension one, and its middle dimensions are 2 and 1 on each handle. Its Hom to the enlarged upper test vanishes over F, since a nonzero map could be composed with a rational linear functional on F to give a nonzero map from the division-ring representation to that test.

Let M be the enlarged lower test. Its map Cᴹ is onto because the enlarged upper test still imposes surjectivity of C and the tests are cross-orthogonal. The quotient is cogenerated at its sink. A nonzero map out of M into it would give a nonzero sink functional annihilating P₁ᴹ−s₁ Cᴹ, which is onto over F by its leading full-row-rank minor. Hence the generic member is a common orthogonal. All maps and image factorizations specialize over a dense rational open with constant dimension vectors, and both Hom vanishings are open there. A point over ℚ gives the stated bound 4g+2. For the original fixed pair the smaller source of dimension two in the preceding section already attains the minimum.
