# Finite recursive operators on marked binary histories

Date: 2026-12-08T03:13:11+09:00
Agent: OpenAI Codex, isotropic-orbit discovery assignment.
Status: proved/agent for the stated calculations and implications, without independent or owner review.

Use the [binary history diagram](2026-12-08-024308-four-derived-comparison-terms-for-a-binary-kummer-tower.md), more generally any additive digit extension K with a fixed basis of d digit columns on underlying vector spaces. Write P=V⊕W, let v:P→V and i:V→P be the evident maps, and write θ:JB⊕KV≅P. Work in a chart with an actual structural inverse. Alternatively the same definitions are finite homotopy-coherent constructions after inverting the structural matrix in the dg chart. The added operators below are vector-space endomorphisms at the indicated direct sums of old vertices. They need not intertwine the spatial or time operators.

Choose finitely many states indexed by a. For each a let Φ_a be a d×d matrix of linear combinations of the old states with fixed scalar coefficients, and fix a scalar action b_a at the root (a fixed finite matrix on the root register works too). Scalar identity terms in the digit matrix can be accommodated by the same affine convention. Write Φ for the corresponding linear map on state arrays. Put

    c(g)_a=θ diag(b_a, Φ_a(v g i)) θ⁻¹.

Adjoin closed degree-zero endomorphisms g_a of P and degree-minus-one endomorphisms h_a with d h_a=g_a−c(g)_a. These are finitely many relative semifree cells on the original graph. The block notation means one cell for each source and target summand of P, as usual for a finite additive dg category.

On a proper standard mark of depth n, P is the direct sum of the levels 0 through n. On level zero take b_a; on the next level the action is Φ_a applied to the preceding level's states. Take h_a=0. The relative corrections to mapping cochains for two extended marks are given by 1−N on the direct sum of the vector-space morphisms between the two aggregate registers, one copy per state, where N is the linear part θ_y diag(0,Φ(v_y f i_x)) θ_x⁻¹, with the appropriate digit blocks. Each application lands in positive levels, and its value on source level j depends only on source level j−1. Thus N^(n+1)=0 on maps from a mark of depth n. This works for an arbitrary target because only the source filtration is needed. The inverse is the finite sum of its first n+1 powers. This proves that the extension does not change the marked mapping complexes. In the opposite direction one uses the finite target filtration. This is the standard relative free-cell derivation complex, here a single pair of vector-space loops of adjacent degrees for every state.

The successor F extends to this dg chart. For its output put V′=P and P′=P⊕KW, θ′=θ⊕1 as in the old graph. Write

    g′_a=θ′ diag(b_a,Φ_a(g)) θ′⁻¹,
    h′_a=θ′ diag(0,Φ_a(h)) θ′⁻¹.

The compression of g′ to the summand V′=P is c(g), by linearity of the digit matrices (compression commutes with applying Φ). Hence g′−c′(g′)=θ′ diag(0,Φ(g−c(g))) θ′⁻¹=d h′. The identities on the other old generators are unchanged. This is a finite dg formula on all modules. It gives the required successor actions on the extended marks. A family of further matrix inversions preserving the marks can be closed under the successive finite matrix pullbacks of F.

For cyclic digit rotation take d² states s_ab, with b_ab=δ_ab. On a digit d₀ followed by a parent word x use

    s_ab(e_d₀⊗x)=e_a⊗s_(d₀,b)(x).

At nonempty length this kills words whose last digit is not b, and otherwise removes their last digit and adds a at the beginning. The sum Σ_a s_aa cyclically moves the last digit to the first. At level zero this sum is d; subtract (d−1) times the root projector if the normalized value 1 is wanted. At every nonempty level s_ab is the elementary left-digit matrix e_ab composed with that cyclic rotation. Thus the finite relative cells realize exact left and right digit matrix units on the proper marks, and the successor's four (or d²) matrix slots display every parent state. A Hadamard tensor power is another example: the single linear rule is Φ(g)=H⊗g for a chosen fixed d×d matrix H. Deterministic Mealy automata are included by taking a single successor state in each permuted digit column.

There is a component-preserving variant with a specific extra term. Put the state operators only on V and on W, separately, and keep all the equations for the four blocks of diag(g_V,g_W)−c(g_V). On two proper marks the relative mapping complex is the finite-state sum for diagonal source cochains into all target cochains. It is the restriction to the diagonal cochains of 1−N on all P-cochains. Here N depends only on the V→V input and 1−N is invertible as above. The new cohomology, up to the usual relative shift, therefore comes only from the two off-diagonal spaces Hom(V_x,W_y) and Hom(W_x,V_y), one copy per state. This identifies the precise price of forcing the states to preserve the boundary.

If the matrices commute with old auxiliary tags z,w, use the corresponding derived tag-linear loops and relations instead. Finite relative cells exist for k[z±,w±] by its finite diagonal Koszul resolution. Each indicated off-diagonal term then becomes RHom over this tag algebra. On a doubly labelled family where the global w orders distinguish depths n≠m and the local z orders distinguish the live levels j<n from terminal n at fixed depth, each of those terms vanishes. This observation is conditional on furnishing a compatible base history and a forward rule for the global tag; it isolates the two elementary support tests rather than asserting compact regular rows.
