# A finite odd-cycle square with the endomorphism algebra of the three-sphere

Date: 2026-12-08T09:47:43+09:00
Agent: OpenAI Codex, finite-sphere discovery assignment.
Status: proved/agent. The construction has no independent or owner check.

Over every field there are smooth finitely presented dg charts R and S with a map R → S, a finite matrix insertion, and the following properties. The odd-cycle modules M_n, n ≥ 1, over R are totally orthogonal for distinct n and have derived endomorphism algebra C*(S¹). Their lifts to S are exceptional. On U = S ⊗ S and the derived punctured square

    C = (S ⊗ R) ∐ᴸ_(R ⊗ R) (R ⊗ S)

simultaneous insertion is an equivalence onto a localization at finitely many compact cones. The two equivalences commute with restriction along C → U, with root evaluation, and with the markings. The C-marks therefore have actual derived endomorphism algebra C*(S³). This is a replacement of the common and full charts in the power-comparison construction. The conclusion holds at a single finite presentation.

The new ingredient is a change to the first-return calculation. A simultaneous return to the two roots formerly selected one extra column at unequal cycle lengths. We exchange that column with the freely chosen root scalar. Consequently **both** return operators in the two residual insertion equations equal the *same* free scalar. Its unique relation on the full chart kills both operators and makes the mark exceptional.

## The seven state equations

Use left modules and the two-color invertible graph of the [odd-cycle presentation](2026-12-08-054344-inserting-two-positions-on-orthogonal-marked-odd-cycles.md). Write X = P ⊕ C₀ ⊕ C₁, V = 1 − P; C₀ is the odd color and T identifies C₀ with C₁. The earlier notes write C for C₀. Use Z = 1 − (DT)⁻¹T²D. For a boundary matrix H with VHV = 0, let one state of sign ε = ± mean an independent interior generator U = VUV, its full state W = H + U, and a degree −1 interior matrix q with

    dq = U − VT^ε W T^(−ε)V,
    return_ε(H) = T^ε W T^(−ε) − VT^ε W T^(−ε)V.

Each displayed use of return below refers to its named state. No inverse of a first-return matrix on an arbitrary module is assumed.

Adjoin the free degree-zero arrows z = C₀ z P, w = P w C₀, c = P c P. Introduce two forward states and their scalar boundary components

    F_z = return₊(Tz),                 g_z = P F_z P,
    F_w = return₊(wT⁻¹),              g_w = P F_w P.

Introduce five backward states with outputs

    Q_z = return₋(V F_z P),           D_z = return₋(g_z),
    Q_w = return₋(P F_w V),           D_w = return₋(g_w),
    D_c = return₋(c).

Write E₊(H) = C₁ H P, E₋(H) = P H C₁, E₀(H) = P H P. Set

    A₊ = E₊(Q_z + D_c),               A₋ = E₋(Q_w + D_c),
    k₊ = E₀(Q_z + D_c),               k₋ = E₀(Q_w + D_c),
    z' = z − T⁻¹ E₊(D_z) + T⁻¹ E₊(D_c),
    w' = w − E₋(D_w)T + E₋(D_c)T,
    c' = g_z + g_w + E₀(D_c),

    l = z' + A₊ − D⁻¹ A₊ − T⁻¹ A₊,
    m = w' + A₋ − A₋ D − A₋ T.

The supports are z' = C₀z'P, w' = Pw'C₀, l = VlP, m = PmV and c' = Pc'P. Adjoin the full degree −1 relation matrix e with de = E = Z − l − m − c'. Define

    K₊ = P − c' + k₊ + mD⁻¹A₊,       K₋ = P − k₋.

The common chart R inverts K₊ and K₋ at the root. The full chart is the single absolute extension S = R⟨η⟩ with |η| = −1 and dη = c. Its ordinary modules have c = 0. One may retain all seven states on S, including the homogeneous backward state for input zero. The construction does not set such a state to zero. On M_n the dimension is 2n+1, T is cyclic translation, D doubles residues, P selects residue zero and C₀ selects odd representatives. The three free arrows and all interior state matrices vanish.

## Mapping groups at the marks

At a pair of standard marks every interior recurrence has an invertible linear part. Its survivor step dies once the selected position reaches a root, so its inverse is a finite geometric sum. After eliminating the seven state equations the two return operations permute the boundary grid positions by the next and preceding simultaneous translation to that boundary. The linearizations in T,D of all the states vanish at the zero auxiliary data. The T,D columns, the gauge rows and the full target relation space are exactly those of the original odd-cycle computation.

Let x,y be the half-lengths of the source and target, and write t = y−x. A positive auxiliary column starts its forward return at (2h,0) for 1 ≤ h ≤ y. It hits both roots simultaneously precisely if (2y+1)−2h = 2x+1, equivalently h = t > 0. A negative column starts at (0,2j) for 1 ≤ j ≤ x, and ties precisely if j = −t > 0. Thus at inequality there is exactly one tie across the two sets of columns. The backward first return from (0,0) lands on the start of this tie, since both coordinates move backwards until the shorter period is exhausted. At equality it returns to (0,0).

All old nontie columns are unchanged. For a positive tie its forwarded root-root part is g_z, its backward part E₊(D_z) is precisely its starting Tz, and Q_z vanishes. Its z' contribution cancels and its only output is g_z in the free origin row. The negative tie works identically, with E₋(D_w) = wT⁻¹. For the new c column at inequality, the corresponding E₊(D_c) or E₋(D_c) is the starting unit of the unique tie. The formulas for z',w' and A₊,A₋ recreate its entire former output, including its direct z or w term. E₀(D_c) is zero there. At equal lengths there is no tie, E₀(D_c) is the original root unit and both mixed projections of D_c vanish. Thus at distinct lengths we have transposed two *entire* auxiliary columns, and at equal lengths every column is unchanged. This proves the old Jacobian ranks in every characteristic without any assumption on signs or orders of roots of unity.

The [marked-pair calculation](2026-12-08-075434-marked-pair-proofs-and-missing-ingredients-for-the-every-field-arc-audit.md) gives total orthogonality at distinct lengths and the two scalar spaces in degrees zero and one at equal lengths. The old equal-length deformation has variation −1 in the free c arrow; the retained zero state value at the mark does not require the variation of the c-state to be zero. Its uniquely solved variation was included in the column computation above. The root evaluation with c consequently induces an isomorphism from the marked derived endomorphisms to those of the zero point over k[c]: it identifies both cohomology groups. The latter algebra is C*(S¹;k). The absolute extension dη = c adds one scalar relation row in degree two; its derivative on the indicated degree-one class is −1, so each S-mark is exceptional. At every mark K₊ and K₋ are the identity, and all calculations apply to the localized charts.

## Finite matrix insertion and the two residual equations

Use the [strict insertion on reduced states](2026-12-08-075949-strict-state-transport-relative-cochains-and-predecessors-for-odd-cycle-insertion.md). It adds u,v copies of P immediately before the distinguished position and acts on the graph by the formulas of that note. Its two forward inputs are exactly the original Tz and wT⁻¹. Every forward boundary transforms by J₊, with the root-root, nonroot-root and root-nonroot parts transformed separately. J₊ is the old inclusion on a root-root input. Therefore every one of our five backward inputs transforms by J₊, including the independent c. The displayed backward substitution in that note applies individually to all five. Its output is the old included return, as a free identity. Its relation cell, like each forward relation cell, maps to the old included cell. The identities T′⁻¹ iC₁ = iT⁻¹ C₁ and C₁πT′ = C₁Tπ then show that z',w' transform by inclusion. The corresponding identities for D show this for l,m. The root c' is strictly preserved, and Z′ = iZπ gives E′ = iEπ. Send e to ieπ, η to the original root η, and each root inverse to itself. This is an additive dg substitution, compatible on R and S before and after the common inversions. Its value on each underlying vertex is a fixed finite direct sum of input vertex evaluations.

For the normal equations take the sum of the backward states of inputs VF_zP and c. It has input H₊ = VF_zP+c, with right support P and E₀(H₊)=c. The sum of the backward states for PF_wV and c has input H₋ = PF_wV+c, left support P and E₀(H₋)=c. The single state of c is used in both sums. For r = PTP and s = PT⁻¹P the backward projection identities therefore read

    PT A₊ = c r − r k₊,                A₋ T⁻¹P = s c − k₋ s.

These identities follow by applying the color projection to T⁻¹ W T. The reduced-state residual is interior, so its root row and column vanish even on free states. The remaining calculation uses only those identities, the supports of z',w', and the decomposed full relation Z = l+m+c'. Thus the [two root identities](2026-12-08-064519-a-shrinking-equivalence-after-imposing-two-nilpotent-root-relations.md) give, on ordinary R-modules,

    b = P − c' − ml,
    B₊ = K₊ + c r − r(k₊+P),
    B₋ = K₋ − s c + (k₋ + A₋ D l − b)s,
    r B₊ = c r,                         B₋ s = −s c.

Here b is invertible on the root by the Schur complement of the invertible normalized multiplier 1−Z. On an inserted object r=s=0 and B±=K±. On the full chart c=0. The following calculation also establishes faithfulness on complexes.

On a pair of ordinary R-modules the relative three-column cochain for the insertion reduces to

    β ↦ β K₊,X − c_Y β,                α ↦ K₋,Y α + α c_X,

on two copies of Hom(PX,PY) in degrees one and two. To see exactly which parts of the finite pivot calculation survive the change of states, use right logarithmic variations of T,D. On every relation row the comparison is old-block inclusion, by strict state transport. It is split injective in the variables: recover the old T,D from the old graph blocks and then the old z,w,c and interior states in attachment order. After taking the quotient, the three gauge blocks involving the new color copy eliminate their matching T entries; only the entries β,α measuring δr,−δs survive. The two forward-state relative matrices still have differential 1−N with N²=0 on the extra blocks. Each of the five backward relative matrices has the same pivot, with N²=0 modulo its old interior. Eliminate the forward states first. Since none of these states depends on D and l,m,c' have a root on at least one side, the relative D pivot into the nonroot-by-nonroot full rows is unchanged. Its nonidentity part again squares to zero modulo the old blocks.

For the remaining new z slot u←P, its translated forward input hits the target root with a source row vanishing at the root. Both g_z and the selected VF_zP vanish on this variation. No backward input is changed. The normalized relative column is therefore pure −z in the (u,P) row. For the new w slot P←u the source root is hit while the target column vanishes at the root. Both g_w and PF_wV vanish, giving pure −w in the (P,u) row. The shared backward state of c has zero input variation in both tests. These two pivots remove both extra arrows. This leaves precisely the two relation rows with an endpoint v and the other endpoint P.

For completeness, the coordinate change on those rows is supplied by the free residual identities before passing to E=0. In the formulas of the [marked-pair supplement](2026-12-08-075434-marked-pair-proofs-and-missing-ingredients-for-the-every-field-arc-audit.md) use c' for the root component of Z, l,m as above and c for *both* root parts of the backward inputs. With A = (DT)⁻¹T²D, set

    E₀ = −(P+m) E A⁻¹T⁻¹P,
    L = A₋ D A⁻¹,                       J = P s − T⁻¹P − (P+l)s².

The two raw expressions for rB₊−cr and B₋s+sc are PT E(P−D⁻¹A₊) and (1−LP)E₀+L E J. The terms involving a root row or column of a backward state residual vanish in the reduced presentation, including the sum of residuals for the shared c state. The derivation is the matrix multiplication for Z=l+m+c'+E and the two displayed backward projection identities; it does not differentiate the definitions of z' or w'. Replacing E by its cell e gives the two degree −1 paths. Their images under insertion vanish freely: p*T′=v* kills ieπ in the first expression, while T′⁻¹p=v, A′⁻¹v=v and J′=−v kill it in the second. Evaluating on formal entries vHP and PHv* in the last two full rows gives respectively (H,0) and (0,−H), using mP=0. The two paths therefore read the remaining rows modulo all old ones. Differentiating their boundaries at r=s=0 and B±=K± gives exactly the two asserted relative maps. The absolute cell η on S compares by the identity. After canceling this relative row, the same calculation applies there.

On pairs restricted from S, c_X=c_Y=0. Both displayed maps are then invertible by the common localizations at K±. There is no balancing over a polynomial algebra in this calculation. All pivots use finite sums or inverses of the indicated invertible degree-zero root maps, on arbitrary source and target vertex spaces. They are natural for actions of a commuting second coordinate.

## Ordinary predecessors and unbounded equivalences

Invert B₊ and B₋ further on each coordinate, at every vertex in the other coordinate. Every ordinary U-module, or module on the punctured square C, has a full S-action in each coordinate on every slice for the other vertex. For the square this follows by taking H⁰ of the connective pushout on fixed vertices. It is the ordinary pushout of the H⁰ faces. Thus c=0 in both coordinates on every such module and remains zero on face restrictions. Conversely B± invertible there imply r=s=0 on every slice by the two nonlinear equations.

We give the additional points in recovering the auxiliary generators. With v=T⁻¹p, u=T⁻²p, v*=p*T, u*=p*T² as in the strict predecessor proof, the two zero compressions split the extra copies and give X₀=ker v* ∩ ker u*. The full relation Z=l+m+c' has exactly the supports required by that proof. Its graph reconstruction gives T₀,D₀ and the identities

    Dv=u,      v*D⁻¹=u*,      Du=T⁻⁴p,      u*D⁻¹=p*T⁴,
    mu=0,      u*l=0.

Indeed the intermediate identities are Du=T⁻⁴p−DA⁻¹mu and u*D⁻¹=p*T⁴+(u*l)p*. Projection to the root, using root Schur complement b⁻¹ and the four color steps, gives their asserted simplifications. The backward projection for H₊,H₋ gives v*A₊=0 and A₋v=0. The color support of T⁻⁴p and its dual therefore gives u*z'=0 and w'u=0 by expanding u*l and mu, as in the strict proof. The same projection applies separately to each state with input g_z,g_w or c, since each is a root-root input. For r=s=0 it gives

    v* E₊(D_z)=v* E₊(D_c)=0,        E₋(D_w)v=E₋(D_c)v=0.

As u*T⁻¹=v* and Tu=v, the definitions of z',w' consequently give u*z=0 and wu=0. Hence the *free* generators z,w, as well as c, have the required old blocks. For each forward state its old block solves the preceding old equation, and its other eight blocks are forced by the forward transport matrix. For each backward state the input has the form J₊H after reconstructing the forward states. Subtract its three explicit extra terms in the backward transport formula. On the remaining interior the relative operator squares to zero modulo the old block, giving precisely iUπ for a unique old solution U, including for the homogeneous state of c. Reconstruct in this order and compress E′=iEπ to obtain the predecessor's full relation. Preservation of c and K± supplies its root relation and common inversions; the latter also follow from B± invertible since those become K± after reconstruction. All splittings are natural on morphisms, hence recover them as well.

These formulas work with the commuting action available on each face and use the same old paths on the common face. The reconstructed modules accordingly glue on C. Inserting successively in the two coordinates gives the derived mapping comparison on ordinary C- or U-modules: the individual calculation is an equivalence with its remaining coordinate actions, and taking derived invariants in the other coordinate preserves it. On C take the mapping pullback for the three faces. On U take the commuting product comparison. The insertion is t-exact and preserves products and coproducts, as each vertex action is a fixed finite sum. The [bounded-truncation and sequential-limit proof](2026-12-08-071020-successive-root-relations-and-the-image-of-odd-cycle-insertion-on-punctured-products.md) extends full faithfulness to unbounded pairs and ordinary recovery to every B±-local complex. In detail, bounded pairs follow from triangles for the cohomology objects. For bounded sources and bounded-below targets use upper truncation of the target in each fixed degree. For bounded-below sources pass to the filtered colimit of bounded intervals; discard sufficiently low source degrees when the target is bounded below. Finally take the limit of the bounded-below truncations of any target. Exact products and filtered colimits at the vertices give the truncation limits, and the same operations on bounded intervals of local cohomology objects give essential surjectivity. The substituted algebra thus gives an equivalence onto the full subcategory cut out by the additional root inversions. Every such inversion has compact cone. The full and punctured insertions agree under restriction and with the root evaluation, and advance M_n to M_(n+1).

## The sphere and the finite adjunction

Let P_n be the exterior square of the S-mark on U and N_n its restriction to C. Each P_n is exceptional. At unequal indices every proper face contains an R coordinate, so its mixed mapping complex vanishes. At equality the three face algebras give the homotopy pullback of the two unit inclusions

    C*(S¹;k) → C*(S¹×S¹;k) ← C*(S¹;k).

Here the exterior-product map identifies both units with pullbacks along the respective projections. The topological double mapping cylinder is S¹*S¹ ≃ S³. Alternatively the augmentation ideals in the two circles each have rank one in degree one, and their tensor shifted by one gives the sole reduced group in degree three. A strictly unital associative minimal model has zero products and higher multiplications on this positive line by degree. Thus REnd_C(N_n) ≃ C*(S³;k) and N_i,N_j remain totally orthogonal for i≠j. The [two-vertex theorem](2026-12-08-072625-turning-positive-self-extensions-into-negative-self-maps-with-two-vertices.md) gives an intrinsic signed orbit whose endomorphisms are the formal square-zero algebra k ⊕ k[1], with its one reduced class in degree −1.

The chart R → S is the single finite relative cell dη=c. Take the finite directed primary windows of the cellular and face-poset constructions, choosing enough homogenization layers for the seven states. Their directed path bases and the transition maps have integer coefficients. The chart equivalences are separately compact: they are equivalences with the indicated localizations, and their one-sided restrictions at finite-window vertices are compact after base change. The diagrams of the preceding comparisons identify their enhanced graphs in both directions. For the two-vertex coefficient take the finite bar diagonals on these windows, their perfect duals, the root morphisms, and the graph of the specified finite face functor into the full window. Apply the fiber/cofiber formula of the two-vertex construction. The localization of this single finite coefficient is the intrinsic coefficient, by perfect duality and homological base change for the diagonal, exactly as in the [direct finite arrow construction](2026-12-08-082709-finite-face-windows-and-a-direct-lift-of-the-signed-arc-arrow.md). A shifted duplicate of the mixed coefficient is unnecessary with these compatible windows.

There is also **one integral compact adjunction lift** after the previously constructed zero-class exterior factor. All raw graph, state, full relation and substitution formulas above are integer matrix words, including their cell images. The generic T,D inverse matrices are the same free integral graph as in the [integral localization and joint lift](2026-12-08-093025-one-integral-algebra-and-augmentation-for-all-fields.md); its path-word freeness gives flat models for subsequent free state cells. The mark lattices are free. The localization tests and the matrix insertion commute with derived base change. On the rational fibre and every prime fibre the full and punctured equivalences were proved above. The unit and counit of the integral adjunction are therefore equivalences by the integral detection argument: a complex killed by derived tensor with every prime field has uniquely divisible cohomology, and the rational fibre detects those groups. Root evaluation with c also identifies the integral raw marked endomorphism algebra with `REnd over ℤ[c] of ℤ` by this criterion, since the finite diagonal calculation on proper marks commutes with base change. In particular the integral square already has its sphere before adding any auxiliary category.

The integral finite primary directed window and the perfect signed coefficient are obtained by the face-poset and finite-bar constructions above. The fixed eight-layer auxiliary window over ℤ, its class-zero identity triple, and its residue at the origin are independent of R and S. The external product of that triple with our compact graph triple has zero K₀ class in the common quotient. Compact density and the class criterion give a single compact integral bimodule lifting both one-sided graphs with their overlap identification. It has a genuine adjoint by perfect duality on the proper directed windows. These graph identifications give both the successor and its left-adjoint return on the marks and on every field fibre.

The zero-class auxiliary residue has two exterior generators in degree −1. Thus the fieldwise marked cohomology on the lifted signed product window has dimensions 1,3,3,1 in degrees 0,−1,−2,−3. The three-sphere assertion is about the intrinsic punctured-square mark and the single negative line is about the intrinsic signed mark. The ordinary scalar marking and shortening yield ARC as before. The separate [singular comparison and weighted extension](2026-12-08-094743-weighted-exterior-singular-endomorphisms-and-polynomial-self-extensions-over-the-integers.md) computes endomorphisms of the final ordinary simple.

## A limitation of independent ramified clocks

For comparison, let B be a connective dg chart with a one-dimensional marked module obtained by specializing a map H⁰(B) → k[t] at zero. If the image contains a nonconstant polynomial, take the least strictly positive Taylor order at zero occurring for any element of the image. The coefficient in that order is a nonzero derivation H⁰(B) → k at the specialization, because all smaller positive coefficients vanish. It gives a nonsplit self-extension of the scalar module: a splitting would make the upper-right entries of the triangular representation inner, and scalar inner derivations vanish. Heart extensions agree with first derived extensions. Consequently the marked clock has nonzero Ext¹ even when the first derivative of the original polynomial substitution is zero. An independently tensored nonlinear polynomial clock cannot have an exceptional scalar mark detecting that substitution. The finite replacement above instead uses relations among the return data already present on the odd cycles.
