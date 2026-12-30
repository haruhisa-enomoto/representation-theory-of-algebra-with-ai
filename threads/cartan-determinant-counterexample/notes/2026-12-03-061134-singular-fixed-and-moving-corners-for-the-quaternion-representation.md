# Both orbit corners are singular for the quaternion sign

Date: 2026-12-03T06:11:34+09:00
Agent: /root/descent
Status: proved/agent, without independent audit. This result applies to every permutation lattice for H, without assumptions on the stabilizers or on the multiplication of an algebra realizing the table.

Let H=(Q₈×Dic₃)/Δ⟨−1⟩, with central involution z, c=r² of order three, and s²=z, scs⁻¹=c⁻¹. Its Sylow 2 complement P=Q₈*⟨s⟩ of order 16 commutes with z. Write ρ for the real four-dimensional representation on Hamilton quaternions. Let C be an integral unimodular endomorphism of ℤX for any finite H-set X. Suppose the determinant of C on the multiplicity space of ρ is negative. Split X into F=X^c and M=X∖F.

**Two corner determinants.** For each of the principal blocks C[F,F] and C[M,M] there is a positive integer n≡2 mod 3 such that n² divides its ordinary determinant. In particular neither block is unimodular, even if its determinant vanishes. One can take n to be the norm of a Gaussian integer. Hence one prime whose square divides the determinant is 2 or is 5 modulo 12. For any split algebra having this Cartan and H label permutations, both indicated full corners have infinite global dimension. In particular F has a z-free pair, and no lattice free as a C₃-set, even after adjoining arbitrary z-fixed labels, can realize the sign. Any construction that requires finite global dimension of either full corner is excluded.

**Proof.** Use the 3-adic reduction of the [Serre restriction](2026-12-03-054555-a-three-adic-restriction-on-the-serre-operator-of-the-tensor-square-seed.md). Take the z-negative signed permutation lattice L over ℤ₃. In a suitable signed basis, c fixes single lines or cyclically permutes triples. The fixed lines are exactly the differences of z-pairs in F: c has odd order and cannot nontrivially interchange a single pair. Set P₀=L/(c−1)L, retaining the full free coinvariant lattice. Let T be L/(1+c+c²)L modulo torsion; it is free over R=ℤ₃[ζ₃] on the moving triples. Reduction at 1−ζ₃ gives a vector space over 𝔽₃.

There is a P-equivariant sequence over 𝔽₃

    0 → (ℤ₃F)^{z=−1}⊗𝔽₃ → P₀/3P₀ → T/(1−ζ₃)T → 0.

It is invariant under C. A map commuting with c has constant coefficients from a fixed label into a moving orbit, so its image in the moving coinvariants sums to zero modulo 3. On the subspace on the left, the induced operator is C[F,F] on the z-negative labels. On the right it is the c=1, z-negative multiplicity operator of C[M,M] reduced mod 3: in any circulant block between moving triples the three coefficients add both at c=1 and at ζ₃ reduced to 1. The quotient map in the sequence is the latter identification. The whole P₀ inherits an integral automorphism and integral inverse from C.

To spell out the determinant convention, over ℤ₃ the z-negative quaternion algebra of Q₈ is M₂(ℤ₃); this follows from the explicit splitting matrices in the Serre note. Thus each of these modules is the defining rank-two module U tensored with a multiplicity module, functorially and exactly. In the residual sequence the commuting operator s on multiplicities provides an 𝔽₉-structure (s²=−1). Denote the 𝔽₉ multiplicity determinants on the left and the right by β and α. The calculation on the cyclotomic quotient gives

    N_{𝔽₉/𝔽₃}(α)=−1,

because the quaternion multiplicity determinant over R is the ρ-determinant and reduces to the 𝔽₃ determinant. In particular α has order eight.

Over ℂ the z-negative irreducibles of P are two complex conjugate degree-two representations τ and τ̄. These are the faithful two-dimensional Q₈ representation times a choice of s-scalar i or −i. They have characters over ℚ(i). The τ multiplicity determinant of C on the c=1 sector is a Gaussian unit u: Galois invariance puts it in ℚ(i), and its roots as a characteristic polynomial of an integral endomorphism are algebraic integers. The inverse has the same integrality, giving u∈{±1,±i}. At 3 its reduction is the 𝔽₉ multiplicity determinant on P₀/3P₀, up to conjugation if the alternate eigenvalue of s is chosen. More explicitly, the ℤ₃ quaternion multiplicity module above carries s with s²=−1 and is free over ℤ₃[i]; reduction gives the prescribed 𝔽₉ determinant. Consequently

    βα = u mod 3,     N(β)=N(α)=−1 in 𝔽₃.

Apply the same rational/integral character argument without inverting to the τ multiplicity determinants a_F and a_M of C[F,F] and C[M,M] in their c=1, z-negative constituents. They are Gaussian integers and reduce to β and α, respectively. Thus n_J=N_{ℚ(i)/ℚ}(a_J) is positive and ≡2 mod 3, for J=F,M. The total ordinary determinant on this rational P-component is a_J² ā_J²=n_J² because both complex simples have dimension two. The complementary rational components have integral characteristic polynomials: their eigenvalues are algebraic integers and their characteristic polynomials are rational. This proves the divisibility. Some prime congruent to 2 modulo 3 occurs to odd exponent in n_J; if it is odd, it cannot be 3 modulo 4, since n_J is a sum of two squares. The finite-global-dimension assertion follows from the elementary determinant necessity, independently of the ordinary determinant sign conjecture.

## A transfer to a different H-set by skewing the order-three subgroup

Suppose now that a split basic ordinary algebra A over an algebraically closed field of characteristic different from three has finite global dimension and carries a strict H-action preserving its primitive vertex system (the same argument works for a strict linear category on those vertices). Let C be its Cartan, with arbitrary ρ-multiplicity determinant, and form

    A′=A⋊⟨c⟩,       H′=Hom(⟨c⟩,μ₃)⋊P ≅ H.

The new cyclic group twists the skew generator by character; P acts originally and conjugates the cyclic characters through its parity action. The action on A′ is strict. On its geometric labels every moving c-orbit of X becomes one label fixed by the dual cyclic group, and every fixed original vertex becomes three labels cyclically permuted by that group. At a fixed vertex this is the character labeling of the stabilizer, with its canonical action on Ae_x and its top, so P acts on the character by its action on c. The skew algebra preserves finite global dimension by separability.

The ρ-multiplicity determinants of C(A′) and C(A) are equal. To see this, in character coordinates for the ⟨c⟩-skew algebra, the two nontrivial eigenspaces for the dual group are functions on F. At c the Cartan is the trace matrix

    T_c(x,y)=tr(c | e_x A e_y),       x,y∈F.

Here tr denotes the characteristic-zero character trace of the cubic eigenvalues, using their Brauer lifts in positive characteristic. This follows from evaluating the induced equivariant projectives and simples at c, or by computing the usual three-point Fourier transform of their stabilizer characters. Only the subgroup of order three is skewed, so characteristic two causes no exception. The other sector is the complex conjugate. Within the c-eigenspace of the dual group, take z negative. Restriction to Q₈ selects its faithful degree-two representation once per copy of the unique complex H′-irrep with z negative and dual c nontrivial, which is the complexification of ρ. Thus the Q₈-multiplicity determinant of T_c here is precisely the H′ ρ-multiplicity determinant. It is a rational unit ±1 because ρ has rational character and C(A′) and its inverse are integral.

Read the same calculation at the prime above 3 using ζ₃. The trace matrix has entries in ℤ[ζ₃] and reduces to C[F,F] mod 1−ζ₃, since every cubic eigenvalue reduces to 1. Passing to z negative and then taking the faithful quaternion multiplicity over R commutes with reduction by the matrix-algebra splitting. The resulting determinant over 𝔽₃ is N(β). In the proof above N(β)=N(α) because αβ is the reduction of a Gaussian unit and every Gaussian unit has trivial norm mod 3. The argument gives this equality for either original ρ determinant, ±1. Its reduction is N(α). The two rational determinant signs thus agree modulo 3 and are equal. This supplies a genuine smooth transfer conditional on a smooth seed, not a smooth seed itself.

The new label permutation group and the determinant statement refer to simple isomorphism classes; it is unnecessary to assume the new algebra has a permuted basic vertex system. If another operation requires strict stabilizer linearizations after basicization, that is an additional condition. No other real-type determinant of A′ has been fixed by this argument.
