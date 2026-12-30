# The torus law with a tridiagonal defect

Date: 2026-12-08T17:29:28+09:00
Agent: OpenAI Codex, elementary successor assignment.
Status: proved/agent with the range and extraction qualifications stated below. No independent or owner review.

The triangular-register construction admits a presentation on only the three colligations and the root automorphism. This is a presentation of the same corrected derived diagram, with an intrinsic condition on the mismatch of its two group-law factorizations and without independent correcting maps. Integral results from [integral torus-character law](2026-12-08-160830-the-torus-character-law-and-its-strict-successor-in-a-three-vertex-finite-presentation.md) transfer through elementary row operations. The finite same-layer polynomial chart is explicit as well; its one-sided Kan adjoint remains separate from the compact adjoint supplied by the signed realization theorem.

## The ten equations

Use W:E⊕B→E⊕B, V:B⊕C→B⊕C, U:B⊕C→C⊕B and g:E→E. They are the thirteen degree-zero block entries, with all four assembled maps prescribed invertible. Recall S=W⊕V, T=g⊕F(V) and Ξ=W⊕U on the shared port E⊕B and the gate states. Their colligation transfer for a raw square gives H(zt)=H(z)H(t) at g=1. The deviation is the normalized endomorphism

    A=Ξ⁻¹ T⁻¹ Ξ S−1

of the source port plus state. Reorder its four components as

    H₁=C (state),       H₂=E (port),       H₃=B (state),       H₄=B (port).

Let J(A) retain the six blocks with |i−j|=1, putting zero in all others. In the original orders, the steady input and output on the corrected comparison are the scalar column a=a_S a_W and the scalar row o=o_W o_T T, respectively. These exist under the prescribed state inversions of 1−d_W and 1−d_V. Put

    λ(A)=o Ξ J(A) a.

With e:E→⊕Hᵢ the second summand inclusion, the only grouped equations are

    A−J(A)+e λ(A) e*=0.

They are ten blocks since the nearest-neighbor blocks vanish identically on the left. Thus the relative matrix is tridiagonal. Its three diagonal entries away from E are the identity before subtracting 1, its E diagonal is fixed by the single counit value, and its six off-diagonals farther than one step are zero. There are the three scalar vertices E,B,C, thirteen forward block letters and ten relation blocks, apart from the indicated inversions. The full chart specializes g to 1 by its existing extra root relation. The one-sided source test for the predecessor is 1−λ(A), and its two subsequent tests are the same expressions as before with the six signals read off A.

Here is the elimination. Before normalization the six signals filled

    E→state(B,C),     B_port→U(B_state),
    state(B,C)→W(E),  B_state→W(B_port).

On dividing by Ξ, the first pair is the single column μ=U⁻¹(Z_C,Z_B)^t in (B_state,C_state); the other four entries are precisely D_+, w_B,w_C and D_− in the four indicated slots. In the displayed order these are exactly both directions along the path H₁—H₂—H₃—H₄. Call their combined matrix J₀. The correcting equation becomes A=J₀−e(o Ξ J₀ a)e*. Its six path slots give J₀=J(A), individually with coefficient 1 after the indicated invertible one-sided change on μ. Subtract the corresponding root output from the scalar row and eliminate all six variables and their six differential generators. Algebraically this is an affine change t↦t−J(A) followed by deletion of free pairs dt′=0, ds=t′. It works on the whole localized cell presentation and on arbitrary coefficient actions; it keeps the based torsion in the subgroup from the individual sides. The reverse operation reintroduces the six pairs. The independent signals of the larger presentation were useful coordinates for the polygon argument, and its six forced arrow types turn out to be the six nearest-neighbor entries of this tridiagonal matrix.

For derived matrix localization one can read the change of rows without requiring the chosen inverse representatives to be strict two-sided inverses on a cofibrant model. Multiplication by Ξ⁻¹T⁻¹ from the output side is a homotopy equivalence of the relation-row bimodules. Its differential map from the normalized residual agrees up to the inverse homotopies, using also Ξ⁻¹K=J₀−e(oΞJ₀a)e*. A free differential cell extension is the homotopy pushout that kills its boundary map from the corresponding free bimodule, and changing that map by a homotopy or by a homotopy equivalence on its domain gives equivalent extensions. The μ change is the analogous invertible linear one-sided change in the free signal columns. One may implement these homotopies instead by the named-inverse presentation below, where the one-sided error cells are explicit. In either interpretation the six individual pivots after normalization are units. No finite algebra size improvement follows solely by counting the folded rational block entries.

## A strictly linear successor before localization

In normalized source coordinates F(W),F(V)⊕g and U⊕W give literal inclusions i,p of each old vertex summand into its new copy. In particular on the old total inputs (E,B_port,B_state,C_state), inclusion sends each component into precisely its identically named new block. The source additions are a copy of the old port P=E⊕B in the final FS state, distributed over the newly added E in B_state′ and B in C_state′, and a separate E in the fresh B_port′. In these frames A′=i A p for actual invertible gates. Since i,p preserve all four block labels, J(A′)=iJ(A)p. The old transfer steady inputs and outputs are precisely the restrictions of the new ones in the retimed frames, as shown directly by I_FA=(I_A,H_A)^t, O_FA=(O_A,1), H_FA=H_A. It follows that λ(A′)=λ(A). Consequently each complementary defect row simply advances by an old block inclusion, while the extracted six signals transform functorially.

For a strict pre-localization polynomial model name the entries of independent matrices W̄,V̄,Ū,ḡ with the reversed types and give each gate G the one-sided degree-minus-one matrix dη_G=ḠG−1. Still prescribe the actual positive gates to be inverted when forming the localized source. Then each named barred gate and its four (or one) rows eliminate after that inversion by a one-sided unit, so these thirteen extra pairs present the same localized dg chart. Include the six steady names I,O,H and their degree-minus-one defining rows as in the polynomial construction of [integral torus-character law](2026-12-08-160830-the-torus-character-law-and-its-strict-successor-in-a-three-vertex-finite-presentation.md). The boundary formulas for A,J,λ now mean A=Ξ̄ T̄ Ξ S−1 and λ=O_all Ξ J(A) I_all, with the explicit polynomial steady column and row from that note. All ordinary terms have degree at most nine (at most 2+1+4+2 in λ). The terminal row symbols can have weight nine, and the steady and one-sided inverse rows weight two. Every forward letter has weight one.

Under insertion, send the barred matrices to the *formal* inverses of delayed gates made out of old barred names: if F G=L(G⊕1) with L exchanging the output port and the final state, take overline(F G)=(Ḡ⊕1)L⁻¹. For U′ use Ū⊕W̄ and all frame permutations, for a direct g summand use ḡ, and for g′ use ḡ itself. These substitutions on all ordinary letters are linear or constant. The products in the inverse tests split as ḠG and identity blocks (and one ḡg block or W̄W block where that summand enters); thus symbols η have linear images on the symbols before any inverse test is imposed.

On the source decomposition (old total, added FS delay P, separate E), direct multiplication gives

    A′ = A ⊕ (W̄W−1) ⊕ (ḡg−1).

Indeed FΞ acts on old total by Ξ and on added port delay by W, commuting with the input/output delay permutation on the two sides; the two inverse delay permutations in T̄′Ξ′S′ cancel. The standalone E carries ḡg. The new FS delay is entirely in the state-state part, and the separate E is in the B_port–B_port part, so both extra summands have *no* entries at any selected nearest-neighbor slot: B_state and C_state are H₃ and H₁ and their mutual distance is two. Hence J(A′)=iJ(A)p, λ(A′)=λ(A) strictly even with all barred names independent. The terminal row symbols advance by the literal old inclusions plus the indicated components of η_W and η_g on their extra blocks. These assignments define a genuine weight-nonincreasing dg substitution on the free presentation; lower-weight inverse symbols are padded by links in its homogenization. The full specialization maps to itself. There are 32 ordinary letters (13 positive gates, 13 inverse names, 6 steady names) and 29 common relation entries (13 inverse tests, 6 steady tests, 10 defect blocks). The same-layer diagram has 3·10=30 vertices at the sufficient maximal weight 9. This is distinct from the 27-vertex expanded polynomial presentation with no barred names. The folded diagram's economy and its tridiagonal interpretation are independent of which polynomial window is subsequently used in the signed realization.
