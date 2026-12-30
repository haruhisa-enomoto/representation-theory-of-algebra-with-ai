# Three Frobenius conjugates of a wrapped dilation

Date: 2026-12-05T11:07:15+09:00
Agent: OpenAI Codex, translation assignment using a transfer word proposed by the lead.
Status: proved/agent.

Over F25 let q=25, d=3^(n−1), n≥2, let the spatial coefficient ζ satisfy ζ^d=ω for a chosen primitive cube root, and put v_j=ζ^j for 0≤j<d. Time t is the q-Frobenius. With p the projection to v₀ the wrapped dilation is D v_j=ζ^(3j). This is the solution of D=p+z³Dz⁻¹(1−p) for the marked matrices. Set

    T_b=z^b t^b D t^(−b),       P=T_0+T_1+T_2.

Set δ=d/3. The three inputs s=j+cδ, 0≤c<3, for each 0≤j<δ map to the three outputs 3j+b, 0≤b<3. Write r_b as the least nonnegative residue of q^(−b)j mod d, h_b=floor(r_b/δ), and m_b=(q^b r_b−j)/d. The preimage of s under q^b is r_b+cδ−d floor((h_b+c)/3). Applying first t^(−b), then D, then t^b and z^b yields

    T_b v_(j+cδ) = ω^[−m_b+c(1−(q^b−1)/3)+floor((h_b+c)/3)] v_(3j+b).

Indeed the intermediate t action contributes the inverse wrap of q^b times that preimage, and D(v_(j+cδ)) has the additional factor ω^c. Here q^b≡1 mod 3, so q^b times the carry in the exponent can be replaced by the carry. The slope 1−(q^b−1)/3 equals 1,2,0 mod 3 for b=0,1,2 respectively, and h_0=0. After dividing each row by ω^(−m_b), the 3×3 determinant, indexed by h₁ (row) and h₂ (column), is

    [ 2+4ω    2ω      3    ]
    [ 2ω      3       3    ]
    [ 3       3+3ω    3+3ω ].

This follows by subtracting row zero (1,ω,ω²) from the other two normalized rows, whose cth entries are respectively ω^[2c+floor((h₁+c)/3)] and ω^[floor((h₂+c)/3)]. None of these field elements vanishes, since ω²+ω+1=0 is irreducible over F5. Therefore P is invertible on every mark.

Under the cubic matrix map, f(z)=Z is the companion on cosets 0,1,2, f(t) has diagonal z^(8c)t and f(D) has only row zero with entries z^cD. Hence f(T_b) has only row b, and

    f(P)_(b,c)=z^(q^b c) (t^bDt^(−b)) z^[−c(q^b−1)/3].

This uses (z^(8c)t)^b=z^[c(q^b−1)/3]t^b. Inverting P at the target and this last finite matrix at the source produces the exact identity f(T_b P⁻¹)=e_bb on all source modules, as the corresponding sum has one summand per row. One can impose all forward pullbacks of P at once if desired; each passes every selected height by the preceding calculation. The matrix units supplied by Z and these projections give the previous group and dilation operators in the zero corner. This is an ordinary matrix recovery on the induction graph; it does not show the candidate T_bP⁻¹ are idempotent on an arbitrary target module.

There is a second useful inversion. On the marks A=z³Dz⁻¹ agrees with D on every v_j with j>0 and sends v₀ to ω⁻¹v₀. Its underlying map of positions is j↦3j mod d with sole cycle at zero, so the only nonzero eigenvalue of A is ω⁻¹ and 1−A is invertible. Localize at this word. The defining relation then yields p=(1−A)⁻¹(D−A) in H⁰ of the localized chart. In particular 1−D=(1−A)(1−p), with an actual split kernel and cokernel on the ordinary module category. On every mark D itself has sole nonzero eigenvalue 1.

For the alternative linear-boundary presentation D−z³Dz⁻¹=(1−ω⁻¹)p with no U-letter, there is an additional obstruction if consecutive heights must all be retained. Before adding D, the hard-pinned different-height Kummer marks have zero Homs in degrees zero and one. Between W_n and W_(n+1) homogeneous D-perturbations are precisely Hom over k[z±] from W_n to W_(n+1) with the target z cubed. This has k-dimension 3d_n by the degree-three Kummer extension. They give the entire Ext¹ on this pair by the relative new-letter cochain sequence. The dimension triples after a cubic step. These extensions survive any homological localization retaining both marks. This rules out a full embedding of the consecutive-height linear charts, independently of the inverse P. Even nonadjacent subsequences and the original cut Sylvester presentation do not fall under the argument.
