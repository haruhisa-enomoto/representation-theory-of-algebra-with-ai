# One commutator suffices for the length comparison over every field

Date: 2026-12-12T11:19:32+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

A length-n shift has transfer series zⁿ. Reading the shift every other tick and concatenating two copies both give z²ⁿ. Linearizing this identity gives too few columns. Here **one commutator** provides all the missing columns. The two extra coordinates in deletion are detected by the first two powers of the comparison and its inverse. These same four tests prove the relative calculation for the adjoint.

This replaces the two auxiliary state matrices of the [two first-exit equations](2026-12-08-160830-two-first-exit-equations-give-a-rank-109-ordinary-factor-and-an-integral-signed-window.md). It uses no choice of scalar, orbit of scalars, group quotient or arithmetic restriction on the length. The later signed construction and the finite lifting of the adjunction are still needed.

## The presentation

Use two vertices E,B, column vectors and composition from right to left. Letters in the following matrices are the individual arrows. Take invertible matrices

    W = (r,b;c,d) on E ⊕ B,       j = g ⊕ J on U = E ⊕ B₁ ⊕ B₂,

where the semicolon in a matrix separates rows, J acts on the two copies of B and g is a root unit. In the full version set g = 1. Add Z : E → B, m : B → E and P : B → B. The first equation and two abbreviations are

    dP − Pd = Zb − cm,          V = Zr + Pc,       w = rm + bP.           (1)

Write p,p* for root inclusion and projection on U and iₐ,πₐ for the state inclusions and projections. Write Wₐ for W acting on the root and state a. Set

    C = W₂ W₁,        D = C + Cp m π₁ C + i₁ V p*,
    R(e,s,t) = (r(e+ms) + bt − ws, c(e+ms) + dt, s).

The remaining equation is

    jR = Dj.                                                             (2)

Invert D. This is one root test. With bars denoting the blocks of W⁻¹, put

    K = 1 + mc,       γ = K(1 + b̄V) − mV.

Indeed C⁻¹D = 1 + p n + l p* with n = mπ₁C, l = C⁻¹i₁V. Its bulk block is the identity and the Schur complement is γ, since np = mc, p*l = b̄V and nl = mV. R is always invertible, by

    R⁻¹(e,s,t) = (r̄(e+wt) + b̄s − mt, t, c̄(e+wt) + d̄s).

Use free degree −1 symbols for the entries of (1) and of A = R⁻¹j⁻¹Dj − 1. Inverses can be taken by matrix localization. More precisely take the invertible free graph on W,J,g, add the other letters and relation symbols and localize at D in the derived sense. The calculation of maps on ordinary modules uses the usual vertex, arrow and relation symbols in degrees 0,1,2. This follows by restriction along the localization and the free graph differential resolution as in the [two-equation presentation](2026-12-08-160830-two-first-exit-equations-give-a-rank-109-ordinary-factor-and-an-integral-signed-window.md). Each additional matrix inverse has prescribed variation. The common presentation has 12 forward entries and 10 relation entries before inversions.

## The marks

For n ≥ 0 take E of rank one, B of rank n, W the cycle on the ordered coordinates 0,1,…,n with 0 the root, and Z,m,P zero. At n = 0 take W = 1. Then R and C are cycles through 2n states based at the root. The first reads the two registers alternately and the second consecutively. Take j to send one order to the other, fixing the root.

Here and below a rectangular variation from length x to length y uses the source values on the right and the target values on the left. First change (m,P) to the independent coordinates (w,Q) = W(m,P)ᵗ, writing column pairs as appropriate. Thus Q = cm + dP. Equation (1) becomes

    Q = Zb + (c̄w + d̄Q)d.

Its Q coefficient is invertible on marks by nilpotence. For a unit column Z in position j and a unit row w in position j, taken separately, the outputs are as follows. Omitted entries are zero.

    input             condition          V position       m position
    Zⱼ, 1 ≤ j ≤ y       j > x                 j−x
                         j ≤ x                                x−j+1
    wⱼ, 1 ≤ j ≤ x       j ≤ y                 y−j+1
                         j > y                                j−y

For Z expand Q = Σ d̄ⁱ Z b dⁱ. For w expand P = Σ d̄ⁱ c̄ w dⁱ. Substitution into V = Zr + Pc and m = r̄w + b̄Q proves the table, including zero-length lines.

For a gate with blocks a,b;c,d, use H(z) = a + zb(1−zd)⁻¹c. On two lines the derivative on all gate variations M is

    (1, zb_y(1−zd_y)⁻¹) M (1, z(1−zd_x)⁻¹c_x)ᵗ.

It gives all polynomials through degree x+y. The root row gives degrees 0,…,x, the root column gives 0,…,y, and the first target state read against source state j gives y+j. Its kernel is the state change of basis. This change is injective by reachability from the root and the dimensions agree over each field. The matrix units give integral sections. The same argument on lengths 2x,2y eliminates the comparison variation δJ, after identifying the two orders by their marked shuffle. Thus (2) reduces to transfer variations with the gate part given up to sign by the derivative of H(z²) − H(z)².

Put a = y−x and use eᵣ for the row z^(2y−r), −2x ≤ r ≤ 2y. The gate columns are

    e_(2h) − e_h − e_(h+a),                    −x ≤ h ≤ y.               (3)

The root gauge is the difference of the h = 0,a inputs up to sign. The common extra variable δg gives the difference of e₀ and e_(2a). For the other columns take the sign Dj − jR. A V in position h adds e_(h−1), and an m in position k adds e_(1−k) − e_(1−2k). Indeed the first state of the cascade at position h has 2y−h+1 remaining ticks. The row π₁C reads a just-updated first state at time k−1, while the alternating first register is read at time 2k−1. Both m contributions go through the full target length 2y. The direct w in position j adds e_(2y−2j+1), with no target delay.

Consequently the table gives precisely

    e_(2h−1) + e_(h−1)        max(a,0) < h ≤ y,
    −e_(1−2k) + e_(1−k)       max(−a,0) < k ≤ x,
    e₀,…,e_(a−1)              if a > 0,
    e₀,…,e_(a+1) descending   if a < 0.                                  (4)

For the last line the two odd terms cancel. The extra linear terms in the first two lines lie strictly closer to the central interval between 0 and 2a than their odd pivots. This strict inequality is useful even in characteristic two.

Eliminate the exterior from the outside in, using (3) at the even rows and (4) at the odd rows. For a > 0 remove rows 0,…,a−1 by (4). For 0 ≤ h < a the largest remaining index of (3) is h+a with coefficient −1. The column h = a duplicates h = 0, and row 2a is left for δg. Reflection r ↦ −r handles a < 0. For a = 0 the central column is −e₀. Thus the full marks have just k in degree zero on the diagonal and just k in degree two off it. The common marks have k in degrees zero and one on the diagonal and vanish off it. The single root specialization g = 1 relates the two calculations. At equality the common tangent is j ↦ λj, with g ↦ λ, so its value on the root specialization is one. All the pivots have coefficient ±1.

## Adding a delay

Write i,τ for the inclusions of B,E into B′ = B ⊕ E and π,ρ for the projections. Set

    U₊ = (d,b)ᵗ,     c₊ = (c,r)ᵗ,     U₋ = (d̄,c̄),     c₋ = (b̄,r̄).

The frame (U₊,c₊) has inverse with rows U₋,c₋. Take

    W′(e,s,u) = (u, c₊e + U₊s),
    Z′ = U₊Z,        m′ = mπ,        P′ = iPπ + iZρ + τwU₋.

Thus w′ = wU₋, V′ = iV, K′ = K and γ′ = γ. The new left side minus right side in (1) is i times the old one times π, by direct multiplication. None of these identities requires (1).

Order the primed comparison spaces as (e,s,t,u,v), putting the two added root coordinates last. For a gate H on the old U write F²H for the gate with output (v, state outputs of H, root output of H, u). Use the following two state changes, which are invertible by triangularity and the W frame.

    T_R(e,s,t,u,v) = (e,s,t, u − wt, v − wU₋(s,u)ᵗ),
    T_C(e,s,t,u,v) = (e,s,cu+dt, ru+bt, v).

They conjugate R′ and D′ to F²R and F²D respectively. Indeed for R′ the new third and fourth state outputs after T_R are r(e+ms)+bt−ws and u−wt. For C′ the change T_C moves the first appended delay through the second gate, giving F²C. The old part of the first register is unchanged by T_C, so the terms Cp mπ₁C and i₁V p* have respectively the same root input correction and the same state output correction with the two common delays appended. Now put

    j′ = T_C⁻¹ (j ⊕ g ⊕ g) T_R.

In these coordinates the two added delays cancel in the normalized comparison, giving A′ = T_R⁻¹(A ⊕ 0 ⊕ 0)T_R. These same rules on the relation symbols give a dg substitution. It respects specialization of g and sends a mark to the next mark, since at the marks it intertwines the two longer cycles fixing their root.

## Deleting a delay on arbitrary ordinary full modules

For any full module satisfying (2), the root entries of R and D and those of their inverses must agree. They give

    r = r² K,                       r̄ = γ⁻¹ K r̄².

For the second identity use p*D⁻¹ = γ⁻¹(K p*C⁻¹ − mπ₁), by the Schur complement above. Invert the two additional maps 1−rK and γ−K r̄. These are units on inserted modules. They force r = r̄ = 0.

Regard this given module as primed. Its W′ has a canonical old state ker b′ and extra summand im c̄′, since b′c̄′ = 1. The gate is then of the displayed form W′ for a unique old W, with the identifications of these summands understood. Use the frame coordinates

    Z′ = U₊ Z + c₊ α,            w′ = wU₋ + βc₋.

The primed equation on Q′ = c′m′ + d′P′ is

    Q′ = Z′ρ + τ w π + i Q π,       Q = U₋ Q′ U₊.

Applying U₋ and U₊ gives Q = Zb + (c̄w + d̄Q)d. Thus with (m,P)ᵗ = W⁻¹(w,Q)ᵗ one obtains the old equation and

    m′ = mπ + αρ,           V′ = iV + τβ,           P′ = iPπ + iZρ + τw′.

The root entries of R′² and R′⁻² are now −β and −α, since w′c′ = β and m′c̄′ = α. The corresponding entries of D′² and D′⁻² are zero. Indeed p*D′ = p*C′, and p*C′i₁′ = 0 because r′ = 0. The root entry of C′² vanishes from its two appended delays. In the inverse direction D′⁻¹p = C′⁻¹p by C′⁻¹D′ = 1 + pn′ + l′p* and r̄′ = 0. Use the inverse root row formula, π₁′ C′⁻¹p = c̄′r̄′ = 0, and the zero root entry of C′⁻². This proves α = β = 0.

The displayed insertion formulas now hold for both gates and the initial unit descends since γ′ = γ. The retimed comparison intertwines F²R and F²D and fixes the root and its covector. Applying the two inverse powers to the root and the two forward powers to its covector shows that it also fixes both added coordinates and their covectors. What remains is the old comparison, satisfying (2). All these operations respect module maps and independent commuting actions. Thus the two additional tests describe the ordinary image exactly.

## The same four root entries split the relative complex

Here is the check needed for the finite returning adjoint. Work at any pair of inserted ordinary full modules, with no finiteness restriction on their states. All rectangular variables have the source action on the right and target action on the left. Divide the vertex, letter and equation complex by the image of the old one, using the retimed coordinates for the comparison and its output. This inclusion splits as graded modules. We detail the pivots to keep track of basis changes on the formal pair of ordinary rings.

First consider W′. Its old variation fills the new-state outputs from the old root and state inputs. For the extra state gauge iaρ + τbπ + τcρ, the root outputs from the old state and τ inputs are −b and −c, and the U₊ component of the state output from τ is −a. The remaining two coordinates are δr′ and δr̄′, the latter being minus c₋ on the state output from τ. This follows by differentiating the inverse. Subtract effects on other letters by elementary changes. At fixed W′ take Z′,w′,Q′ as before. Modulo old slots the extra inputs are α,β and the entries of Q′ outside i(−)π. The latter entries pivot by identity in the Q′ equation, since its feedback d̄′Q′d′ lies in i(−)π. In the relative quotient with these equations zero the new components of m′ and V′ are αρ and τβ. For the common comparison at full endpoints remove the identical old δg slot, including its contribution on the two extra coordinates.

Write R₀ = F²R at each endpoint, and H = j⁻¹Dj in retimed coordinates, so at the endpoints H = R₀. The normalized defect is R₀⁻¹H − 1 when the first gate is held fixed. Write L for a variation of the normalized defect and u,v for the inclusions of the first and second added coordinates. The four differentials of the root entries of the differences of powers of the two gates, in order 1, −1, 2, −2, are

    v* L p,                         −p* L v,
    u* L p + v* L R₀ p,            −p* L u − p* R₀⁻¹ L v.                 (5)

These formulas follow by the product and inverse rules, using H = R₀ at the endpoints, even when both gates vary. For example the derivative of H minus the first gate is R₀ L. All four rows vanish on old residuals. They replace the four remaining root-to-delay and delay-to-root rows by a triangular operation with unit diagonal up to signs. Indeed R₀p has no root component, and the same holds for p*R₀⁻¹. The added terms in (5) therefore use only bulk entries.

On the input side the first two rows of (5) give −δr′ and −δr̄′ by the root identities. With these variations zero and the extra Q′ entries eliminated, the last two rows give β and α by the second-power calculation. These statements are identities at arbitrary pairs. They can also be read by using upper triangular matrices with an arbitrary rectangular off-diagonal. In particular the tests vanish on every remaining variation of the state comparison.

Only the bulk entries of the normalized defect outside the old block and the corresponding comparison variables remain. Write the latter variation as the endpoint comparison on the target times a state matrix φ, modulo the old block. Up to sign its map to the remaining bulk entries is

    φ ↦ φ − bulk(R₀,Y⁻¹) φ bulk(R₀,X),

where X,Y index the source and target and bulk deletes the root row and column. The second term is strictly triangular on the quotient. Under the left factor a row drops from v to u to old, and an old row stays old. Under precomposition by the right factor the same holds for column positions. Every surviving nonold slot drops in at least one position. Thus the remaining matrix is unitriangular.

All frame changes above multiply by a matrix over one endpoint at a fixed opposite vertex. The other changes consist of signs, permutations and elementary operations, including the corrections from differentiating a frame. The relative complex splits into disks this way even on the formal pair of ordinary coefficient rings. In particular it supplies both the derived comparison and the basis information required for finite lifting.

## A quadratic presentation and the route to ordinary ARC

Keep the twelve entries W,J,g,Z,m,P. Use ten more letters defined quadratically by

    h = rm,       a = cm,       f = bP,       V = Zr + Pc,
    (s₀,s₁,s₂) = (cg,dJ₁₁,dJ₁₂),
    (t₀,t₁,t₂) = (rg,bJ₁₁,bJ₁₂) + h(s₀,s₁,s₂).

Use (1) and the following nine entries of (2), with row triples denoted by s and t.

    ( gr,    −gf,          gb   )     ( rt + b(0,J₂₁,J₂₂) )
    ( J₁₁c,  J₁₁a + J₁₂,  J₁₁d )  =  ( s + as + (Vg,0,0) )
    ( J₂₁c,  J₂₁a + J₂₂,  J₂₁d )     ( ct + d(0,J₂₁,J₂₂) )

Indeed s = π₁ Cj, so the input correction in D adds hs to the intermediate root row and as to the first state row. Clearing the normalized residual uses only the left multiplier jR. The new letters cancel against their definitions with identity pivots. This gives 22 letters and 20 equations in the common diagram, 21 with the full root equation g−1. After folding, localize W,J,g and D as above. The nonlinear word D can be tested there, or by a finite linearization using extra identity blocks.

For detail on the ordinary size, take three layers of E,B, four identity links and each letter on each adjacent layer. Impose the 22 commutation squares with the links and the padded equations from layer zero to two. Their differentials are independent over every field. After the commutations, words have a unique padded form, and a dependence of the padded equations would give a dependence of their Jacobian rows at length one, where both vertices have rank one. The computation of H² on this diagonal and the invertible changes above exclude this. Thus the integral lattice is primitive. The quadratic quiver has no paths of length three, and the relation cells map injectively onto the ideal, so it gives the ordinary folded-window input of the [three-layer construction](2026-12-08-160830-two-first-exit-equations-give-a-rank-109-ordinary-factor-and-an-integral-signed-window.md#the-six-vertex-ordinary-factor-and-its-signed-window).

The shifted-simple dual of the full window has rank

    6 + (4 + 2·22) + (22 + 21) = 97.

The reverse relation symbols are the products of reversed arrow pairs with coefficients read from their relations. In particular the two reversed root links multiply to minus the root specialization symbol, since only g−1 has a constant root term. This is the primitive source-to-sink socle line, and deleting it gives rank 96. These ranks measure a leaf, not the final algebra.

Here are the remaining inputs to the fieldwise refutation, all at proved/agent.

1. The full and common diagrams form a pair differing by one root relation. One can keep g and attach the degree −1 cell with differential g−1 in the full version, eliminating the pair before imposing invertibility of g. Insertion fixes this cell. The [punctured square](2026-12-08-115217-one-socle-relation-and-its-exterior-square-produce-the-three-sphere.md) takes the full tensor square and its proper faces. The fiber of full to proper-face mappings on marks is the tensor square of the one-dimensional root boundary in degree two. At unequal heights it maps isomorphically to the full degree-four group. At equal heights only the full identity remains, giving the punctured mark its identity and one degree-three class.
2. For the full square and proper faces the ordinary image of insertion is the simultaneous local condition for the two extra root tests in each coordinate. On a proper-face module every coordinate occurs on a full face, so g acts by 1 on all ordinary slices. The deletion and relative comparison above commute with the other actions. Taking derived invariants for those actions and the finite limit over faces preserves the comparison. The [extension by truncations](2026-12-08-071020-successive-root-relations-and-the-image-of-odd-cycle-insertion-on-punctured-products.md) gives the homological localizations on all modules. This argument needs no assertion for common pairs with unrestricted g.
3. Use the [finite face and signed windows](2026-12-08-082709-finite-face-windows-and-a-direct-lift-of-the-signed-arc-arrow.md). The root is fixed and the single specialization is preserved. The [two readings](2026-12-08-212103-two-restrictions-of-the-punctured-cube-give-the-signed-orbit.md) give orthogonal signed marks with the reduced self-map in degree 2−3 = −1. In the [based diagonal calculation](2026-12-08-104133-whitehead-torsion-and-the-direct-compact-lift-of-a-single-sphere.md) substitute the relative disk operations (5) and the bulk elimination for the leaf comparison. This is permissible on the formal ordinary pair, including the g slot. Layer differences and new definitions split by unit pivots. Tensor products, exchanged duals and triangular cones preserve the allowed operations. The vertex lists still change by (E,B) ↦ (E,B⊕E), so individual lifts are the same as in the previous window.
4. [Lifting one operation at a time](2026-12-12-105739-lifting-the-returning-adjoint-by-elementary-operations-on-the-original-window.md) gives the finite returning adjoint over any field. The ordinary realization there and the [line of square-zero arrows](2026-12-12-063439-a-line-of-square-zero-arrows-turns-a-returning-complex-into-an-ordinary-arc-algebra.md) give an ordinary nonprojective module with all positive regular and self-extensions zero. In particular this works directly over every finite field, including the prime field of two elements.

The new calculation is the input up to the two root tests and their based contraction. It replaces the two separate comparisons of lengths by the compatibility of one matrix P with the shift d. The square, signed arrow and finite denominators still contribute to the size of the witness.
