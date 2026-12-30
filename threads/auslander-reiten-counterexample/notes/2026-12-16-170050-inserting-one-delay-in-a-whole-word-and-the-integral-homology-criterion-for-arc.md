# Inserting one delay in a whole word and the integral homology criterion for ARC

Date: 2026-12-16T17:00:50+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Use the words, diagrams and presentation complexes X,Y of [the local system construction](2026-12-16-165756-from-word-substitutions-to-orthogonal-copies-of-a-space-of-local-systems.md). Write M_{ij} for the number of occurrences of letter j in w_i.

**Theorem.** If det(I−M)=±1 the constant lines at all weights give the input for the integral signed square and its ambient adjunction. Thus each such substitution gives a finite free ordinary ℤ-algebra and finite free representation with infinite projective dimension and both positive ARC vanishings over every nonzero commutative ring. Over fields the projective-free part is indecomposable with scalar stable endomorphisms, singular self-maps of ranks 1,2,1 in degrees 0,−1,−2, and quadratic Betti growth.

More generally over a field it suffices that this determinant be nonzero in that field. This test is equivalent to Y being acyclic in reduced homology over the given coefficient ring. When it fails we do not infer a nonexistence result for other ARC constructions.

Indeed after collapsing the h edge with its disk the cellular boundary on the pinned space is I−M up to transpose and signs. It follows that on the constant lines the common cochains have just the unit and one class in degree one, detected by the h edge, and the pinned cochains have just the unit. With the unequal-weight calculation this is the required input on maps. **The nontrivial issue is that the shift must respect the ambient categories as well.** We prove it here.

## 1. Insertion before taking any solutions

Use the [directed dg presentations with free relation cells](2026-12-12-123127-a-direct-finite-field-refutation-by-comparing-two-shifts.md#4-finite-diagrams-for-matrix-equations), taking the same layers and links before and after pinning. On the charts invert the matrices specified in the word construction. We use D for a state block and d for a word length. Bars refer to the blocks of W⁻¹. For each alphabet letter enlarge B to B⊕E with inclusions i,τ₀ and projections π,ρ. Put

    U=(D,b)ᵗ,       C=(c,r)ᵗ,        U₋=(D̄,c̄),      C₋=(b̄,r̄).

The last two rows invert the first two columns. Apply [cotangent insertion](2026-12-16-092511-the-cotangent-bundle-of-based-rational-maps-and-the-two-doublings.md#3-insertion-as-extension-by-zero-on-two-normal-directions) simultaneously to the d−1 copies. Omitting each copy index t,

    W'(e,s,u)=(u,Ce+Us),       Z'=U Z,       m'=mπ,
    P'=iPπ+iZρ+τ₀ l U₋,        l'=l U₋,      V'=iV.

The last two identities and the formula for the new moment defect i(old defect)π hold before imposing the equations. Each modified occurrence gate W'(t) is insertion in W(t), by multiplication of the blocks. Hence it stays invertible.

For any old system H denote by H⁺ the system with d final delays. Its input is e, the old states and u₁,…,u_d. Its output is u_d, the old state outputs, the old root output and u₁,…,u_{d−1}. In C_i' move each added delay past all the subsequent gates in the word. Passing a delay followed by an invertible gate L into the opposite order uses L itself on the delayed value and the state of L. Indeed replacing those entries (u,s) by L(u,s) gives the new output register and the state after the pending input. This is an invertible change of state coordinates fixing the root, before the relations. Thus there is a change T_C taking C_i' to C_i⁺.

For R_i', retain all old state coordinates s₁,…,s_d. Change the added entries by

    v_j = u_j − Σ_{t+j>d} l_t U₋(s_{t+j−d},u_{t+j−d})ᵗ
              − Σ_{t+j≤d} l_t s_{t+j},                  1≤j≤d.            (1)

This change T_R is triangular with identity diagonal since t≤d−1. The new root output is v_d. After updating, U₋ on the first state pair gives s_d and on every later pair gives its previous value one position earlier. Thus v_j updates to v_{j−1} for j>1, while v₁ updates to the old R_i root output. This proves that T_R takes R_i' to R_i⁺.

Keep g unchanged. In the two new coordinate systems use the old state comparison J_i and g_i on **all d added registers**. This works whether the input root comparison is g_i or the identity. Indeed the first added register receives the old output. For a precise check write

    j_out=g_i⊕J_i,       j_in=g_i^ε⊕J_i,        A=R_i⁻¹ j_out⁻¹ C_i j_in−1.

The system R_i is invertible, by reading the last d−1 outputs and using W_i⁻¹. Thus A is a change of relation coordinates. In the enlarged system its new value is T_R⁻¹(A⊕0)T_R. These formulas on defects give the substitution on free relation symbols as well. It fixes the pin symbol, and the restriction to the root, loop and pin is unchanged.

## 2. The inverse on ordinary actions

It suffices to test the pinned actions for recovery of objects in the square. We require no finite-dimensionality. The same comparison on mapping complexes will be proved both with and without the pin relation between those objects.

Here are the additional open tests on the shifted side. In the following paragraph all matrices are those of the **given** object, before recovery. At a modified occurrence the root entries of the gate and inverse gate are

    r κ,                γ⁻¹ κ r̄,          γ=κ(1+b̄V)−m V.

For the second formula apply the Schur complement to W⁻¹ W(t), whose state block is the identity. Thus γ is already a unit. For a word i let A_i be the product of root entries on the right part u_i, and B_i the product of their inverse-gate root entries in reverse order. These are products of blocks, without inverting a root entry. The root equations from the comparison and its inverse on pinned objects read

    r_i=r_{τ(i)} A_i,                r̄_i=B_i r̄_{τ(i)}.

Require invertibility of the two block matrices giving these linear equations with all terms on the left, acting by right multiplication on a row of unknowns in the first case and by left multiplication on a column in the second. They are identity at every insertion since u_i is nonempty. The tests force r_i=r̄_i=0 simultaneously. All tests use finite matrices with the specified inverses, hence are compact tests on the finite presentations by clearing inverses.

Now use primes for the given shifted object. At every letter, b' c̄'=1 splits the state as ker b' plus im c̄'. The gate is uniquely in insertion form after this change of frame. The old gate is invertible by the decomposition of the given one. For each moment copy the [one-copy elimination](2026-12-12-123127-a-direct-finite-field-refutation-by-comparing-two-shifts.md#6-adding-and-removing-one-state) gives

    Z'=U Z+C α,      l'=l U₋+β C₋,     m'=mπ+αρ,
    P'=iPπ+iZρ+τ₀ l',                 V'=iV+τ₀ β,

where the old moment holds and the remaining free entries are α=m' c̄' and β=l' c'. For instance take Q'=c'm'+D'P', so the moment is Q'=Z'b'+(c̄'l'+D̄'Q') D'. The slot U₋ Q' U gives the old equation and all entries outside the old block are solved directly. This step can be made independently d−1 times.

All d factors of C_i' now have zero root entries in both directions by the root formulas, even before α,β vanish. Therefore its powers 1 through d, and −1 through −d, have zero root entries. This follows by multiplying the first-return series of the factors in each direction. The forward series starts in degree d for the product, and the coefficient of z^{l−1} measures first returns at time l. If all earlier entries are zero it also measures the root entry of the l-th power.

In R_i' the forward power t+1, after the preceding tests, has root entry −β_t for 1≤t<d. Start with the root input. At time t the t-th state is c' on that input and all earlier states are in its image, as the last state has not yet been used. Thus only l'_t c' remains. In reverse, the rule on a root and states (e,s₁,…,s_d) is

    ( r̄'(e+Σ l'_j s_{j+1}) + b̄' s₁ − Σ m'_j s_{j+1},
      s₂,…,s_d, c̄'(e+Σ l'_j s_{j+1}) + D̄' s₁ ).

The inverse power t+1 likewise gives −α_{d−t}, in that order. This forces all extra entries zero. In particular the modified gates are insertions in the old modified gates, which must therefore be invertible.

In the frames of §1 the given comparison intertwines R_i⁺ with C_i⁺ and fixes the root and its covector. The first d inverse powers applied to the root and first d forward powers applied to its covector identify all the added coordinates and their projections. The remaining isomorphism is exactly the old state comparison. Everything commutes with maps of solutions and with additional commuting actions.

## 3. The inverse on maps

Use upper triangular blocks to differentiate the substitution on arbitrary pairs of these inserted pinned actions. We detail the quotient of the three-term complex by the old one. The old slots embed with graded splittings, using the state frames, the projection to the old moments and the old blocks of the normalized defects. Vertex changes in the new frames are the induced changes on the old and added summands.

At each gate, as in [derived recovery for two delays](2026-12-12-123127-a-direct-finite-field-refutation-by-comparing-two-shifts.md#6-adding-and-removing-one-state), the extra state gauge cancels the variations on the two state-to-root blocks and the U component of the last state input. Indeed a change iaρ+τ₀bπ+τ₀cρ gives −b,−c,−a on those three slots. Beyond the old gate variations this leaves δr' and δr̄'. At fixed gate, the calculation with Q' cancels its new entries by the identity in each copy, leaving α,β and the old variables. This only uses D̄' Q' D' supported on the old block. The root variation δg including its effect on added coordinates is already in the old complex. The added pin slot, when present, is unchanged.

Use R₀=R_i⁺ in the chosen frames and let L be the variation of the normalized defect there, so the two sides of the comparison differ to first order by R₀ L. Write p,p* for root inclusion and projection and u_j,u_j* for the added registers. The root differences of the first d powers give, at exponent k,

    Σ_{a=0}^{k−1} p* R₀^{k−a} L R₀^a p,

and for exponent −k they give

    −Σ_{a=0}^{k−1} p* R₀^{−a} L R₀^{−(k−a)} p.

Left powers use the target and right powers the source. For 1≤k≤d the a=0 terms are u_{d−k+1}* L p and −p* L u_{d−k+1}. Other terms involve only state-to-state slots outside the old block, since the shorter powers have zero root entries. These rows therefore replace exactly the 2d missing root slots. Exponent ±1 pivots on the two root variations at the given gate. Indeed the derivatives of the root products of the d factors vanish, as d≥2. Once these two variations are zero at all gates, the triangular higher-power identities of §2 pivot on the β and α slots. They are valid to first order with only the extra moment equations imposed, since the old moment does not enter the power tests. All these power rows vanish on the old complex.

Only the new state entries of the comparison variation and defect remain. Write the former relative to the target comparison as φ. Up to sign the map on these slots is

    φ ↦ φ − state(R₀⁻¹)_target φ state(R₀)_source

modulo the old block. Here state deletes the root row and column. Each added row or column of the second term moves from d towards 1 and then into the old states. Old positions stay old. Thus the second operator is nilpotent on the quotient and the map is invertible. This proves the relative acyclicity, also before adding the pin slot.

## 4. Applying the integral square

For clarity we specify how far the general constructions are being used.

* Localize the finite directed dg models at the given tests, with the extra tests of §2 on the shifted side. Take the product of two coordinates with both individual pin cells and omit the relation interchanging their homotopies, as in [the signed square](2026-12-16-124815-a-join-and-a-finite-arc-module-from-the-projective-line.md#1-a-product-without-the-last-relation). Each pin goes from the first layer to the last at the root, so the two orders give the same single missing relation with the Koszul sign. Its restriction detects the degree-three class. This follows from the calculation with the full and common maps in the first paragraph of this note.
* On each face of the square both underlying coordinates of an ordinary object satisfy the pin, since each occurs on a pinned face. Consequently §§1–3, applied with outside actions, give the shift equivalence on this square. For details on extension from ordinary objects use [finite diagrams and the truncation argument](2026-12-12-123127-a-direct-finite-field-refutation-by-comparing-two-shifts.md#4-finite-diagrams-for-matrix-equations). The pushout square can equivalently be calculated on diagrams with invertible transitions, since the free pin extensions with the two alternating orders compute the homotopy pushout as in the linked signed square. The elementary eliminations are natural on rectangular Hom spaces. Thus they apply on the products one coordinate at a time, taking the three-term diagonal in the other coordinate, and then on the homotopy pullback. In particular the common calculation is needed on pinned endpoints, with all common maps. No unproved equivalence on unrestricted common objects is required.
* The substitution preserves the root links, loop and free pin symbol. Hence it transports the two end evaluations, the pin slot and the omitted relation as in [the alternating attachment and its transport](2026-12-16-124815-a-join-and-a-finite-arc-module-from-the-projective-line.md#3-changing-the-sign-of-the-surviving-degree). The resulting marks have self-maps in degrees 0 and −1 only, one free line in each, and zero maps between distinct weights. For the finite lifting step each evaluation under the shift is unchanged or enlarged by the root, with explicit inclusions and projections. The two lists of vertex evaluations therefore generate one another by finite cones, also on the product by increasing number of state coordinates. Equivalently the inverse uses the cone of the split root inclusion. These properties suffice for the [two-arrow lift over ℤ](2026-12-16-124815-a-join-and-a-finite-arc-module-from-the-projective-line.md#5-a-finite-ambient-adjunction). The auxiliary pair of arrows adds the second degree −1 factor. We obtain a perfect kernel with right adjoint carrying each mark to the next, with invertible counit back at each mark.
* Each coordinate has vertex size linear in n+1 and the product has size comparable with (n+1)². The cohomological bounds are uniform. Apply [the ordinary syzygy theorem](2026-12-16-104150-ordinary-syzygies-translate-the-marks-and-betti-numbers-read-the-size-of-the-iterates.md) and its [integral specialization](2026-12-16-124815-a-join-and-a-finite-arc-module-from-the-projective-line.md#6-ordinary-conclusion). This gives precisely the stated vanishing, nonperfection, singular self-maps and growth. A finite-field size optimization is not involved.

The argument supplies a family controlled by a cellular homology condition. In particular it distinguishes the role of the degree d power operation from that of the one loop used in the pin.
