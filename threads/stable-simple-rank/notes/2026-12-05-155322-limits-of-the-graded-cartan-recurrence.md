# The graded syzygy recurrence does not determine the simple count

Date: 2026-12-05T15:53:22+09:00
Agent: Codex /root/finitefield
Status: proved/agent, without independent or owner review.

The [graded projective-map identities](2026-12-05-150452-graded-projective-maps-cartan-signatures-and-simple-counts.md) have a numerical model with unequal matrix sizes. The source Cartan matrix occurs for an algebra. The proposed target and the projective-map entries are formal Laurent polynomials.

Take m=2, n=1 and c=128. For an integer Laurent matrix Z let Z₊ be its coefficientwise positive part. All powers in entrywise inequalities below refer to the usual product of nonnegative Laurent matrices or polynomials. Put x=2(1+t+t⁻¹), a=t⁶⁴, P=1+a², and set

    U=[[1+x²,x],[x,1]],           C=U diag(1,a) Uᵗ,       R=C−I,
    K=a² U diag(1,0) Uᵗ,         D=C+K=U diag(P,a) Uᵗ.

The matrix U has determinant one and is invariant under degree reversal. Thus D is c-reciprocal and nonnegative. Its diagonal contains I+t^128 I since the entries of the first column of U have positive constants. Its determinant is aP. The one-by-one matrix P is the graded Cartan matrix of the symmetric algebra k[z]/z² with deg z=128. The cokernels of P and D over Z[t,t⁻¹] agree by unimodular equivalence, since a is a unit. In particular their ordinary stable Grothendieck groups also agree.

Here are finite syzygy data for C. Let M₀=E₀=I, M₁=R, and for 1≤r≤17 set E_r=M_r−I and M_{r+1}=C E_r−M_r. Then for 1≤r≤18,

    M_r=R^r−Σ_{j=0}^{r−2} R^j C.

The diagonal constant terms give R≥4I. By bounding each earlier power of R geometrically by a later power,

    Σ_{j=0}^{r−2} R^j C = Σ_{j=1}^{r−1}R^j + Σ_{j=0}^{r−2}R^j ≤ (1/3+1/12)R^r.

Consequently M_r≥(7/12)R^r, and 0≤E_r≤M_r throughout these steps. The later states are

    Z=C⁻¹−Σ_{i=0}^{17}(−1)^i E_i,     E₁₈=Z₊,     E₁₉=(−Z)₊,
    M₁₉=C E₁₉,                         M₂₀=0.

Telescoping the recurrence through r=17 gives C Z=M₁₈, because 18 is even. This gives the required recurrences at r=18,19.

To see E₁₈≤M₁₈, first note that R₁₁≥x⁴ and R₁₂=R₂₁≥x³. In the (i,j) entry of R^18 use the single path whose sixteen interior matrix products at vertex 1 use R₁₁ and whose two exterior factors are R_i1 and R_1j. Thus every entry of R^18 dominates x^70. On the other hand

    U⁻¹=[[1,−x],[−x,1+x²]],     C⁻¹=U⁻¹ diag(1,a⁻¹) U⁻¹.

The absolute coefficient polynomial of each C⁻¹ entry is bounded by x²+4 t⁻⁶⁴ x⁴. Since x≥2 and x≥2t⁻¹, this bound is at most (2⁻⁶⁶+4·2⁻⁶⁴)x⁶⁸ ≤ x⁶⁸. As x²≥4, every |(C⁻¹)_ij|≤(R^18)_ij/4. Furthermore E_i≤R^i for 0≤i≤17 and Σ_{i=0}^{17}R^i≤R^18/3. Therefore

    |Z|≤(1/4+1/3) R^18=(7/12)R^18≤M₁₈.

Finally M₁₉−E₁₉=(C−I)E₁₉≥0. All inequalities are coefficientwise. This proves all positivity requirements without a long numerical table.

Construct the infinite recurrence separately for each column j, beginning with one state (j,0,0). A state (i,q,h) has phase q from 0 through 19, and contributes t^h M_q eᵢ to m_r and t^h E_q eᵢ to a_r. At the next step retain (i,q+1,h) when q<19. Also insert (b,0,h+d) with multiplicity the coefficient of t^d in (K E_q eᵢ)_b. The total contribution at the next step is t^h(M_{q+1}+K E_q)eᵢ, giving m_r+m_{r+1}=D a_r. Every step has finite support, m₀=a₀=I, and 0≤a_r≤m_r. Every E_q has least degree ≥−68: powers R^i down to i≤17 have degrees ≥−4i, and the explicit C⁻¹ has degrees ≥−68. Similarly each M_q has least degree ≥−72. Every entry of K has degrees ≥124. A reset therefore increases the shift by ≥56, and every branch resets at least floor(r/20) times by depth r. In particular m_r and a_r have degrees ≥56 floor(r/20)−72 ≥ r−91.

The full unimodular block relation with this D can be satisfied by a matrix of nonnegative Laurent polynomials. Write T* for transpose after t↦t⁻¹ and put

    H₀=[[P,a,0],[a,0,0],[0,0,−a]],
    u=1+x²,                    y=3(1+a+a⁻¹)u,
    W=[[1,y,y],[0,1,−x],[0,−x,u]],       H=W* H₀ W.

The matrices W and H₀ are unimodular over Z[t,t⁻¹], and H₀=a² H₀*, so H=a² H*. Its upper-left block is P. The bottom block of W is U⁻¹. From the explicit inverse of the upper-left two-by-two block of H₀ one obtains −a²(H₀⁻¹)_BB=diag(P,a). Block triangular inversion of W now gives −a²(H⁻¹)_BB=D. To check entrywise nonnegativity write k=(1,−x), v=(−x,u) for the bottom two rows of W without the left column. Their coefficientwise absolute values are at most u at each coordinate. Since y*=y, the mixed entries of H are P y+a k_j or their c-graded transposes. For each i,j in the bottom block the expression is

    P y²+a y(k_i+k_j)−a v_i v_j.

We have y≥u, y≥3au and y²≥3a y u≥a(2yu+u²). These inequalities show all displayed entries are nonnegative. Thus this example meets reciprocal symmetry, the integral Smith obstruction, Jacobi with its correct shift, a nonnegative unimodular projective-map matrix, the forward syzygy recurrences, and escaping Betti weights together. It still furnishes no actual modules or stable equivalence: its rank-one source has only a single indecomposable nonprojective module.

## Valuation tests for an actual graded algebra

Let B be a split basic finite-dimensional integer-graded algebra with formal Cartan matrix C_B(t), and choose degree-zero primitive idempotents. Assume the minimum internal degree among generators in term r of all minimal simple resolutions tends to positive infinity. The following arguments concern this actual algebra.

**Auxiliary positive grading.** If the underlying B admits a second nonnegative grading by u for which the radical has positive grades, the valuation for the given t-grading is zero. Over an algebraically closed field, simultaneous gradability follows by conjugating a maximal torus containing the u-cocharacter to one containing the given cocharacter. A torus fixing the simple residues admits an invariant set of lifts of the primitive vertex idempotents: lift in the weight-zero subalgebra, whose projection to B/J is onto by diagonalizability. For the induced independent weights (even if the torus actions are dependent) let C=C_B(t,u). In the bigraded minimal resolutions all u-degrees are nonnegative. By t-escape their alternating sum E has entries in Z[u]((t)), since only finitely many terms contribute below any fixed bound and there are only finitely many negative weights in total. Telescoping composition vectors gives CE=I, as the syzygies also escape in t (they are images of the projective terms, and the internal degrees of B are bounded). Hence the lowest t coefficient of det C is a unit of Z[u] and so is ±1. As C(t,0)=I this coefficient has exponent zero and is +1. Setting u=1 proves the assertion. More generally, if the u-grading is nonnegative with radical in degree ≥0, its zero-degree algebra supplies the same t valuation as B, by identical specialization. The associated-graded radical filtration alone supplies neither a commuting grading on B nor control on high Ext weights after degeneration.

**Reduction to arbitrary finite-global-dimension bases.** Take any split basic Z-graded D of finite global dimension g and its symmetric trivial extension B=D⋉D*. Write d for D's given internal grading, reversed on D*. Let u=0 on D and u=1 on D*. In a minimal bigraded simple projective resolution over B each generating degree d is ≥−Mr in term r, where −M bounds below the d-weights of homogeneous radical elements, M≥0: the new top is generated in the radical of the preceding projective. The minimum u-degree is ≥floor(r/(g+1)): the lowest occupied u-strand is a minimal projective resolution over D because there are no terms below it, and it vanishes after at most g+1 steps. Regrade by d+Lu for a positive integer L≥(M+1)(g+1). Then the weights are ≥r−L, the Frobenius socle has degree L, and the graded Cartan matrix is C_D(t)+t^L C_D(t⁻¹)^tr. Finite global dimension supplies a Laurent-polynomial inverse for C_D(t). For all sufficiently large L, I+t^L C_D(t)⁻¹C_D(t⁻¹)^tr is the identity modulo t and integral polynomial. Thus val det C_B=val det C_D. Reversing d reverses the latter valuation, because det C_D(t) is a Laurent unit. In particular, nonpositive valuation for every symmetric example with the indicated slope forces zero exponent of the Laurent Cartan determinant of *every* split finite-global-dimension mixed-graded algebra. Negative cycles alone are not excluded: take D to be the two-arrow cycle with a single zero relation of length two, both arrow weights −1. Its simple resolutions end in at most two steps; giving the trivial extension a large L leaves a negative Ext¹ cycle and forces the positive slope.

**An algebraic criterion using all endomorphisms.** Assume B split basic, k algebraically closed, a genuine Z-grading with vertex-fixing action ρ and the weights of the minimal simple projective generators V_r escaping uniformly to +infinity. Let X be the reduced variety of all E-pointwise-fixing algebra endomorphisms f of B, E the split vertex algebra; every such f takes J to J as a nilpotent element has zero image in every one-dimensional residue. Write C(f)_{ij}=tr(f on e_i B e_j). The valuation at zero of det C(ρ(t)f) is constant on each connected component of X. To see this, write P_r as a direct sum of graded B e_j[p] for the resolving complex of E with right vertex labels. Lift id_E to an f-semilinear chain map Φ_f:P→P, equivalently a B-linear map into the restriction through f of the same resolution; the target is exact. Modulo J the induced map on each V_r identifies with the action of f on Tor^B_r(E,E). This action is regular in f, since the canonical bar action on its finite-dimensional chain groups in each degree is polynomial and passes to fixed homology. For the algebraic function matrix E_r(t,f) on X use the trace of ρ(t)f on these Tor spaces at each pair of vertices. Each P_r-weight escapes as well, because its minimal generator weight escapes and B has bounded internal degrees. The linear chain map ρ(t)Φ_f therefore admits coefficientwise finite alternating weighted traces: projecting to a fixed internal degree commutes with the differential since the latter is homogeneous, and the endomorphism at that degree has Euler trace I upon summing over r. In each diagonal summand B e_j[p] the lift before ρ(t) has the form b↦f(b)(λe_j+x), with x in e_jJe_j and λ its diagonal coefficient on V_r. The x-term has zero trace after ρ(t) as it strictly raises the finite radical filtration. Off-diagonal summand terms have zero trace. Therefore C(ρ(t)f)Σ_r(−1)^r E_r(t,f)=I in k[X]((t)), by evaluation at k-points and reducedness. On each irreducible component the coordinate ring is a domain, so the lowest t coefficient of det C(ρ(t)f) is a unit and survives at all points. The exponents match on intersecting components, as claimed. For f=id the original integral leading coefficient is a unit ±1 by graded escape, hence remains nonzero after any scalar-field specialization. For f equal to the vertex augmentation C(ρ(t)f)=I. It follows that identity and augmentation in the same connected component suffice to prove val det C_B=0, even if the homotopy consists of endomorphisms not commuting with the grading. When gl.dim is finite the same identity uses a finite Tor sum and works with ρ and f independently. The virtual matrix has no endomorphism action yet.
