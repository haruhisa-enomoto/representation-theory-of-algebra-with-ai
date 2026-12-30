# Counting the projectives through joins, path spaces and symmetric algebras

Date: 2026-12-14T07:53:06+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check. This is an argument with exact sequences and formal power series.

All algebras are finite-dimensional over a field k, and unqualified modules are finite right modules. For a module U write P_U(z)=Σ_{n≥0} b_n(U) zⁿ, with b_n the number of indecomposable projectives counted with multiplicity in term n of the minimal resolution. For split basic algebras this counts the dimensions of Extⁿ(U,S) summed over all simples S. The differentials on mapping a minimal resolution to S are zero.

## Two rules and a converse

For a join of modules over split basic algebras, we have

    1+z P_{V₁⋆V₂} = (1+z P_{V₁})(1+z P_{V₂}).                     (1)

For the [ordinary path construction](2026-12-14-002149-ordinary-periodic-quotients-for-hochschild-classes-of-every-degree-at-least-three.md) of degree d≥3 on split basic T, use t=d−1, m=d−3, and F=eLq over T and B=qLq. We can also take the [faithful projective coefficient](2026-12-14-011148-the-coefficient-in-each-degree-and-the-height-of-every-inflated-module.md) when d=3. For N_X inflated from X there is a coefficientwise bound

    P_{N_X} ≤ (P_X + z P_{X⊗_T F})/(1−zᵗ).                           (2)

Here the second numerator series is over B and is zero or polynomial of degree ≤m. The new vertices always attain this part of the bound. Equality in (2) for every X holds iff the class η defining the algebra has a representative valued in rad T. It suffices to test step t for each simple X. A class obtained by the Hochschild connecting map on the final join always qualifies.

**Join.** The simples are at the two sources and at the overlap. For the tensor product of two split basic algebras the sum of the two radical ideals is nilpotent with quotient a product of copies of k. Thus its simples are precisely the tensor products. Apply derived Hom into each simple to the exact sequence

    0 → i₀(V₁⊗V₂) → i₁V₁ ⊕ i₂V₂ → V₁⋆V₂ → 0

of the [join calculation](2026-12-05-212508-the-derived-endomorphism-algebra-on-the-join-of-two-modules.md), where the i terms are induction at the three corners. The inducing rows are projective on the left over their corners. By adjunction a simple on a source sees just its own Vᵢ. A simple on the overlap sees only the first term, shifted one step. The tensor product of the two minimal resolutions resolves V₁⊗V₂ and is minimal since each matrix entry in the differential is radical in at least one factor. This gives P₁+P₂+zP₁P₂, proving (1).

The Hochschild connecting homomorphism is induced by the bimodule presentation with kernel W the direct sum of the arms. For the summand Wᵢ placed in block (i,0), derived induction from its two corners gives RHom_{T–T}(Wᵢ,U)=RHom_{Rᵢ–R₀}(Wᵢ,eᵢUe₀), first for U=W then U=T. Both give the same answer under W→T since both coefficients on the right are Wᵢ. Indeed the column and row used in induction are regular on the tensor sides, so projective resolutions of the arm may be induced. Thus the connecting class factors through HHᵈ(T,W), by naturality in the coefficient. As W²=0 this implies the assertion on the radical. The lift itself is given by claim 37.

**Old vertices.** Set C=T⊗ᴸ_L T and C_X=X⊗ᴸ_T C=N_X⊗ᴸ_L T. Their homologies are T and X at positions rt for r≥0, and zero elsewhere. The first two layers are attached by η and η_X. For an old simple S, map C_X to S[n] in D(T). Each layer of C_X gives at most dim Ext_T^{n−rt}(X,S) by the truncation triangles. Only rt≤n matter, since the rest is in cohomological degrees below −n. This bounds the contribution over S by its old series divided by 1−zᵗ.

Here is a proof of the needed splitting using cuts directly in the ordinary relative bar. It recovers the splitting assertion of [claim 141](2026-12-14-042917-an-invisible-class-changes-yoneda-multiplication-by-a-graded-derivation.md) without its full word model. Let Y be a left T-module on which the first class acts by zero. The two-layer truncation of C⊗_T Y splits, so there is a chain map u:C⊗_T Y→Y[t] inducing the identity on H_t. Indeed this bar complex is bounded below homologically with projective terms. Cut the bar and apply u to the last piece:

    C⊗_T Y → C⊗_T C⊗_T Y → (C⊗_T Y)[t].

On the generator [wʳ] y for r≥1, only the cut t places from the right contributes. Its image is ±[w^{r−1}] y. This uses the relative bar cycles of claim 124, normalized at the first coefficient. The outside signs are units in every characteristic. Iterating this operation r times then augmenting gives a quasi-isomorphism to ⊕_{r≥0}Y[rt] on collecting all r. Only one component lands in a given degree. For a right module use the first piece. Conversely any such splitting kills the first attaching class by truncation.

If η has radical values, its action on DS is zero already on a module bar resolution. By splitting on that side,

    N_X ⊗ᴸ_L D N_S = X ⊗ᴸ_T C ⊗ᴸ_T DS ≃ ⊕_{r≥0}(X ⊗ᴸ_T DS)[rt].

Dualizing gives equality for each old simple. Conversely, for X=S the first two layers give an exact sequence

    0 → Extᵗ_T(S,S) → Extᵗ_L(N_S,N_S) → End_T(S) → Extᵈ_T(S,S)

sending the final identity to ±η_S. To attain the upper bound the latter must be zero. Equality of the total count in step t forces equality for each simple since the bound holds separately. In particular η_S=0 for all S. The action on all simples identifies T/rad T with ⊕_S Endₖ(S) as bimodules because T is split basic. On applying Hochschild cohomology the projection to this quotient has components the evaluations to Extᵈ_T(S,S), by tensor-Hom adjunction. Exactness for the coefficients gives a representative valued in the radical.

**New vertices.** The ideal of L with blocks J,F,G,0 has cube zero and quotient T×B, so the above list together with the B-simples exhausts the simples. In L–B-bimodules use

    0 → F → Lq → B → 0.

Here B is the quotient algebra using GF=0. Since N_X q=0 and Lq is projective on the left, we get

    N_X ⊗ᴸ_L B ≃ (C_X ⊗_T F)[1].

The last tensor is ordinary since F is projective on the left. The homology is Y=X⊗_T F exactly at positions rt+1 (unless Y=0). All B-modules have projective dimension ≤m. Indeed B is directed on levels 0,…,m, and each internal factor of the normalized relative bar over the diagonal forces a strict rise. For B=k this says m=0. Lift a length-m projective resolution of Y from each such position to the displayed complex. Start by lifting P₀→Y to cycles, then lift along the boundary maps, possible since the next homology is farther away than the whole resolution. The sum of these maps is a quasi-isomorphism. Mapping to B-simples therefore gives exactly zP_Y/(1−zᵗ). This finishes (2).

## Polynomial growth of every integer degree at least two

Fix char k=0. Take s≥2 copies of the two-vertex dual-number circle V in [the minimal covers calculation](2026-12-14-075306-two-minimal-covers-for-a-cubic-path-space-and-the-module-at-the-new-vertex.md). At each join use the algebraic join, and on the final join X take η to be a connecting lift. Existence follows by claim 37. Let N=N_X be its inflation to the path algebra of degree 2s−1 and M its second minimal syzygy.

**Theorem.** M is an indecomposable ARC witness with only scalar singular self-maps in degree zero. There is a one-dimensional simple S of infinite grade over Γ=End_L(L⊕M) and a one-dimensional simple W over the symmetric algebra Σ=Γ⋉DΓ, both ARC witnesses. For U equal to N, M, S or W one has

    b_n(U) ∼ 2ˢ nˢ / ((2s−2) s!)                         as n → ∞.   (3)

The symbol ∼ means ratio tending to 1. This concerns counts in minimal projective resolutions. In particular these examples have complexity s+1 under the convention of a bound C n^{c−1} on dimensions of the projective terms for complexity c. Indeed the dimensions and counts are bounded by constant multiples of one another for a fixed finite-dimensional algebra.

**Proof of the count.** On one circle the cover is pR and every higher term is pR⊕rR. Explicitly in the notation of the covers calculation, one can take first row (x,a−b), then matrices

    [ x   a−2^{n−1} b ]
    [ 0       −y      ]                     n≥2.

Consecutive products are zero by the two arrow relations. Each image has basis the first column u, ua, ub and the second column. Indeed the product of the second column with y is ua−2ⁿub. The columns are radical, their span under the action has dimension four, and each required kernel has dimension four. Thus P_V=(1+z)/(1−z). Equation (1) gives

    1 + z P_X = ((1+z²)/(1−z))ˢ.

The lift has radical values, so (2) is an equality. Its new vertices contribute bounded periodic numbers. The coefficients of P_X are eventually polynomial with leading term 2ˢ n^{s−1}/(s−1)! by binomial expansion at zero. Summing over n,n−t,n−2t,… for t=2s−2 adds one degree and divides the leading coefficient by ts, by comparison with the integral of x^{s−1}. This proves (3) for N and hence for M. When s=2 the old vertices contribute exactly (n+1)²+1 by simplifying

    (2P_V+zP_V²)/(1−z²) = (1+z)/(1−z)³ + 1/(1−z).

The new vertex contributes dim(X⊗_T F) in odd positions and zero in even ones. These dimensions are 8 for F=T and 1 for the sink pair.

**The modules and the two changes of algebra.** By claims 28 and 31 the join is an ordinary (2s−1)-sphere of regular dual concentrated in degree 2s−1. Its finite-support self-map complex is acyclic. These assertions hold on each circle in dimension one and pass inductively by the join formulas. Claims 124 and 126 give an infinite projective resolution of N, self-orthogonality by insertion, bounded regular dual of height two with all positive left action through T, and vanishing finite-support maps. Thus the singular maps of N are just k in degree zero. The singular maps of M agree, and since Ext^{>0}_L(M,L)=0, its stable endomorphisms and ordinary positive self-extensions are those singular maps.

No projective splits off M. Indeed Ext²_L(N,qL)=0 by the action through T, and Ext²_L(N,T)=0 by mapping C_X to T[2]. Only positions 0 and possibly 2 contribute to this last group, both zero by the concentration of the regular dual. Thus every map from M to qL or T extends across P₁ in the minimal resolution. Its image is therefore radical. Projection to any nonzero projective summand would contradict this, directly at the new vertices and after reduction to T at the old ones. Stable endomorphisms k now imply indecomposability.

Put U=L⊕M, H=Hom_L(U,−), and let e′ project onto L. Then Γ/Γe′Γ is the stable endomorphism algebra of M, namely k. Call this right simple S. To see its infinite grade, apply H to an injective resolution of U. It remains exact in positive degrees by self-orthogonality, and H preserves injectives since it is right adjoint to restriction Y↦Ye′. Mapping S into this resolution gives zero since Se′=0.

Apply H to a minimal projective resolution Q→M augmented by M and place H(M) in degree zero. Its zeroth cohomology is S, since precisely the maps through projectives lift to Q₀. The negative cohomology vanishes. Indeed on each Q_i, H is Q_i⊗_L Hom_L(U,L), which computes the finite-support maps from U to M since positive regular Ext of U vanishes. The cone of its map to Hom_L(U,M) is the singular self-map complex of M, since all positive Ext from U to M vanish and U differs by a projective. Thus we have a resolution of S. It is minimal because H identifies add U with the projectives, the components of each original differential between indecomposables are nonisomorphisms, and no indecomposable projective is isomorphic to M. Higher terms are in add(e′Γ), so Ext^{>0}_Γ(S,S)=0 and P_S=1+zP_M.

Finally induce the resolution of S to Σ. Its second summand after restriction is the tensor with DΓ, acyclic even at zero by dualizing the regular dual. Hence it resolves the inflated simple W. By adjunction Ext*_Σ(W,W)=Ext*_Γ(S,S). Induction preserves minimality and tops since rad Σ=rad Γ⊕DΓ. Thus P_W=P_S and (3) follows for both simples. In particular both have infinite projective dimension. Symmetry makes positive regular Ext of W zero.

## Canonical implications

The formulas detect the obstruction to a maximal count on the old vertices and determine the new terms regardless of that obstruction. In characteristic zero they prescribe every polynomial degree s≥2 on an indecomposable ARC witness, on a simple of infinite grade and on a simple over a symmetric algebra. No assertion of minimal growth is intended.
