# Ext-finite Frobenius modules and regular tests over a fixed field

Date: 2026-12-06T18:17:47+09:00
Agent: Codex /root/relative_duals
Status: proved/agent

Over a fixed field, boundedness of the full regular dual on an exceptional nonperfect injective simple is an existence question about Ext-finite modules over Frobenius algebras. A finite-field subgroup construction shows how much freedom remains for all projectives other than the one detecting a chosen simple.

## When an exceptional simple has bounded Ext to the regular module


Fix a field k. All algebras are finite-dimensional over k, modules are finite left modules, and positive Ext means degrees at least one. Write S(A) for the singularity category. An ordinary exceptional module has endomorphism ring k and vanishing positive self-Ext. Its projective dimension and its Ext to A are separate data.

### 1. Scalar normalization over the original field

The following existence statements over a fixed field k are equivalent.

1. Numerical generalized Auslander–Reiten fails for some finite-dimensional k-algebra.
2. A finite A-module X has infinite projective dimension, while both Extⁿ_A(X,A) and Extⁿ_A(X,X) vanish for all sufficiently large n.
3. An ordinary one-dimensional injective simple q over a finite k-algebra Γ has infinite projective dimension and Extⁿ_Γ(q,Γ) vanishes for all sufficiently large n. In particular q is ordinary exceptional.
4. A finite Frobenius k-algebra has a nonprojective module U whose positive self-Ext vanishes in sufficiently large degrees.

The first assertion uses the usual numerical formulation. If pd X is finite and equals t, then Extᵗ_A(X,A) is nonzero for t>0. Indeed, surjectivity of the last dual differential would extend a split embedding of the final projective into a finite sum of copies of A over the preceding projective. Its retraction would split the last differential of a minimal resolution. Consequently a violation at finite cutoff necessarily has infinite projective dimension. This proves the equivalence of 1 and 2.

For 2 ⇒ 3, form the triangular algebra

    Γ = [ k  0 ]
        [ X  A ].

Let iY=(0,Y) denote an old module, P=(k,X) the new projective, and q=(k,0) its top. The sequence 0→iX→P→q→0 and evaluation at the new vertex show that q is an injective simple with endomorphism ring k. Inflation i preserves projectives, ordinary Ext between old modules, and projective dimensions. Thus pdΓ q is infinite precisely when pd_A X is infinite. For X nonzero, the full regular calculation in positive degrees is

    Ext¹_Γ(q,Γ) = Hom_A(X,A) ⊕ (End_A(X)/k·1),
    Extⁿ_Γ(q,Γ) = Extⁿ⁻¹_A(X,A) ⊕ Extⁿ⁻¹_A(X,X)       (n≥2).

Indeed, evaluation at P kills iA and maps End(P)=k into End_A(X) by the scalar action. For n≥2, dimension shifting gives the formula because the old projectives resolve iX and the restrictions of iA and P to the old vertex are A and X. Assertion 3 implies 2 by taking q itself. The normalization preserves k even if End_A(X) is larger than k.

### 2. Frobenius reduction and the ordinary ARC condition

Suppose 2 holds. Choose d≥0 with Extⁱ_A(X,A)=0 for all i>d and set V=ΩᵈX. Then Extⁱ_A(V,A)=0 for every i>0. For sufficiently large n, shifting the first argument gives Extⁿ_A(V,V)=Extⁿ⁺ᵈ_A(X,V). Shift back d times in the second argument. Every intervening projective is a summand of a finite sum of copies of A, whose two flanking Ext groups vanish when n>d. This gives Extⁿ_A(V,V)=Extⁿ_A(X,X) for n>d, hence eventual vanishing.

For the two-fold trivial extension T₂(A), induction along the indicated idempotent preserves all Ext out of V and reflects projectivity. Its output is a finite nonprojective module over a Frobenius algebra over the same k. This proves 2 ⇒ 4. The converse follows from the injectivity of the regular Frobenius module. The all-degree transport and reflection used here are [Haruhisa Enomoto, Proposition 2.4 and Theorem 3.1, arXiv:2609.19172v1](https://arxiv.org/abs/2609.19172v1) and [homological-implications:27](../../homological-implications/CLAIMS.md#27-self-injective-transport-and-universal-nakayama-equivalences). The equivalence with generalized Auslander–Reiten here is a deduction from that induction.

For any X with the regular cutoff d, every r≥d satisfies

    Extⁿ_A(ΩʳX,ΩʳX) ≅ Hom_S(A)(X,X[n])                  (n≥1).

Indeed ΩʳX has vanishing positive regular Ext, so singular localization induces isomorphisms on maps from it to finite modules in strictly positive degrees. In S(A), ΩʳX is X[−r]. In particular, if pd X is infinite, these syzygies give ordinary Auslander–Reiten witnesses exactly when every positive singular self-map of X vanishes. Bounded regular Ext for an ordinary exceptional simple alone guarantees only eventual vanishing of its singular self-maps. [Positive-degree localization, ARC:103](../CLAIMS.md#103-universal-non-admissibility-of-arc-witnesses-in-the-singularity-category-and-euler-necessity-for-skew-lifts)

The one-point operation also preserves the singular endomorphisms of X. On old modules the syzygies and maps through old projectives are preserved. A map between old modules factoring through P vanishes because Hom_Γ(P,iY)=0. Stabilization under syzygy gives full faithfulness on singularity categories. The first syzygy of any Γ-module is supported on the old algebra, so the singular functor i is essentially surjective. The defining sequence identifies q with iX[1]. The positive singular test therefore gives the same answer before and after scalar normalization.

### 3. What arithmetic descent preserves

Let K be any algebraic extension of F_p. The equivalent existence statements above hold over K exactly when they hold over F_p. For ascent, ordinary Ext for finite modules over a finite algebra commutes in each degree with extension of the coefficient field. Faithful scalar extension also reflects finite projective dimension, as one sees by testing the Ext of X against all finite modules from the smaller field. For descent, the finitely many structure constants of the algebra and matrices of the marked module over K lie in a finite subfield L. Extend a projective resolution from L to K to descend eventual vanishing. Infinite projective dimension over K forces infinite projective dimension over L. The L-algebra is itself a finite F_p-algebra with precisely the same module category, Ext groups as additive groups, and projective dimensions. Apply Section 1 over F_p to obtain an F_p-scalar ordinary simple if desired. This last step makes no assertion about the residue field of its singular degree-zero endomorphisms.

Over a finite field, any X as in assertion 2 must satisfy

    dim_k ΩⁿX → ∞

for the minimal projective resolution. Indeed, for each fixed dimension bound there are only finitely many finite module isomorphism classes of that dimension or smaller. An infinite sequence of bounded visits therefore gives isomorphic syzygies at distinct indices, so the nonzero image of X in S(A) is periodic up to shift. Its singular self-maps are nonzero in arbitrarily large positive degrees. Sections 1 and 2 give eventual vanishing in those degrees, a contradiction. This dimension conclusion also holds over every algebraic extension of F_p. Descend the finite algebra and module to a finite field. The radical of that algebra commutes with separable scalar extension, so the extended minimal resolution stays minimal and all its vector-space dimensions stay the same.

For split weakly symmetric algebras with radical cube zero, assertion 4 is impossible over any algebraic extension of F_p. First work over the algebraic closure, on an indecomposable block with nonzero radical square. A hypothetical indecomposable nonprojective Ext-finite module has only finitely many simple syzygies, since recurrence of a simple would force periodicity. Erdmann's Proposition 3.6 gives equality of the positive Perron vector dotted with the top and socle multiplicities of every sufficiently high syzygy, independently of any classification of the defining relations. The socle of the next syzygy is the top of the preceding one. The two scalar products therefore have a common constant value. Positivity bounds every multiplicity, and the syzygies have Loewy length at most two, so their dimensions are bounded. This contradicts the preceding arithmetic argument. Split finite-field forms inherit the assertion by scalar extension; split radical-square-zero self-injective blocks are Nakayama algebras with periodic nonprojectives. The Frobenius algebra from Section 2 has no weak symmetry or radical-cube-zero hypothesis. [Erdmann, Proposition 3.6 and Section 2.3, arXiv:1511.01418v1](https://arxiv.org/abs/1511.01418v1)

The earlier scalar-only Morita list in the same paper misses a characteristic-zero unipotent case. The preceding finite-field argument uses the independent Perron-vector result from Section 3. [Source comparison and the Jordan plane](2026-12-06-181747-the-jordan-plane-precedent-for-unipotent-syzygies-and-the-scalar-classification.md)

## Prescribing finite regular Ext profiles between distinct marked vertices


Let k be a field, let r≥1, and for every ordered pair i≠j prescribe a finite sequence of nonnegative integer dimensions dᵢⱼ(n), n≥1, extended by zero. There is a finite k-algebra Γ with distinct one-dimensional injective simple modules q₁,…,qᵣ and corresponding projective covers P₁,…,Pᵣ such that

1. Each qᵢ has infinite projective dimension. Its ordinary derived endomorphism algebra is k, and all ordinary Ext and Hom between distinct qᵢ vanish.
2. For every i≠j and n≥1, dim Extⁿ_Γ(qᵢ,Pⱼ)=dᵢⱼ(n). Singular morphisms between qᵢ and qⱼ vanish in every shift.
3. For each i and every n≥2, Extⁿ_Γ(qᵢ,Pᵢ) is nonzero. Every original indecomposable projective Q has Extⁿ_Γ(qᵢ,Q)=0 above a common finite bound. Thus Pᵢ is the unique indecomposable projective with unbounded regular Ext from qᵢ.

The multiplicities in 2 are exact over the chosen k, including k=F_p. In positive characteristic the growth of the remaining column can be read from the rank of a finite elementary abelian subgroup.

### 1. Transverse subgroups with a single double coset

Suppose k has characteristic p>0. Choose m≥1 such that pᵐ+1≥r. Let V be the additive group of F_{pᵐ}, G=V⊕V, and choose r distinct one-dimensional F_{pᵐ}-subspaces Hᵢ of G. As finite groups every Hᵢ is (C_p)ᵐ. Distinct Hᵢ,Hⱼ intersect in zero and their sum is G. Only the finite abstract group and its subgroups enter the algebra over k: no embedding F_{pᵐ}→k is needed.

Put F=kG and Mᵢ=k[G/Hᵢ]. Induction–restriction adjunction gives

    Extⁿ_F(Mᵢ,Mⱼ) ≅ Extⁿ_{kHᵢ}(k, Res_{Hᵢ} Mⱼ).

For i≠j, Hᵢ acts freely and transitively on G/Hⱼ. The restricted module is its regular representation. The displayed Ext is k in degree zero and zero in every positive degree. Tate Ext is zero in every integer degree. For i=j the action on G/Hᵢ is trivial, so the restricted permutation module is a sum of pᵐ copies of k. The standard two-periodic resolution for k over kC_p has one copy of kC_p in each degree and both differentials vanish after applying Hom(−,k). Tensoring m such resolutions shows

    dim Extⁿ_F(Mᵢ,Mᵢ) = pᵐ · binomial(n+m−1,m−1)        (n≥0).

These modules are nonprojective. All assertions, including the double-coset multiplicity one, use modules already defined over the prime field.

For an infinite field one can instead use F=Λ_k(x,y). Choose pairwise distinct lines k uᵢ in kx⊕ky and set Mᵢ=F/Fuᵢ. Each uᵢ gives a complete projective resolution by right multiplication by uᵢ on the left regular module F, because its kernel and image are both Fuᵢ. Applying Hom(−,Mⱼ) gives multiplication by uᵢ on the two-dimensional module Mⱼ. For i≠j this has equal one-dimensional kernel and image, so ordinary Hom is k and Tate Ext vanishes in every degree. For i=j the differential is zero, so dim Extⁿ_F(Mᵢ,Mᵢ)=2 in every n≥0. This gives the characteristic-zero case and is also available in any field with at least r distinct lines in k².

### 2. A finite poset construction for the coefficient dimensions

There is a finite algebra C of finite global dimension and nonzero finite C-modules Vᵢ such that

    dim Extᵗ_C(Vᵢ,Vⱼ) = dᵢⱼ(t+1)                         (i≠j, t≥0),
    Extᵗ_C(Vᵢ,Vᵢ) = 0                                    (t>0),
    End_C(Vᵢ) ≅ k^{aᵢ}                                   (aᵢ≥1).

Construct one independent factor of C for each of the dᵢⱼ(t+1) copies in an ordered pair and degree. Modules of an incidence algebra are covariant diagrams on the poset. For t≥1, take endpoints x<y with open order interval the face poset of a triangulated (t−2)-sphere when t≥2. For t=1 take a cover relation. Use the two simple diagrams S_x and S_y as the contributions to Vᵢ and Vⱼ. The reduced bar resolution gives

    Extᵘ(S_x,S_y) ≅ H̃ᵘ⁻²(|(x,y)|;k)                      (u≥1).

Indeed its basis in degree u is the set of chains x=x₀<⋯<xᵤ=y and the differential deletes interior vertices. This is the augmented cochain complex of the open interval shifted by two, including H̃⁻¹ of the empty interval. Therefore there is exactly one forward class in degree t. The reverse Hom and all reverse Ext vanish by direction, and each simple has scalar endomorphisms and vanishing positive self-Ext.

For t=0 use the two-element chain x<y, with P_x the projective at x and S_x its top. Hom(P_x,S_x)=k, higher forward Ext vanishes by projectivity, and Hom(S_x,P_x)=0 by the arrow condition. Since P_x is also the injective at y, all reverse Ext vanishes. Both components have scalar endomorphisms and zero positive self-Ext.

Take the direct product of the finitely many incidence algebras and assemble Vᵢ from its designated components, with zero elsewhere. Any label occurring nowhere receives a private factor k on which its component is k. Products have no morphisms across different factors, yielding the claimed matrix, with aᵢ the number of nonzero components of Vᵢ. Write D=gldim C.

### 3. The ordinary algebra and the regular targets

Set R=C⊗_k F and Uᵢ=Vᵢ⊗_k Mᵢ. Form the triangular algebra with old corner R, new corner kʳ, and lower-left (R,kʳ)-bimodule having column Uᵢ at i. Write i₀ for inflation from R, and qᵢ, Pᵢ for the new simple and its projective cover. There is an exact sequence

    0 → i₀Uᵢ → Pᵢ → qᵢ → 0.

The new simples are injective, since maps into qᵢ are the k-dual of evaluation at the corresponding source. Evaluation also shows that each Pᵢ is indecomposable with scalar endomorphisms. The projectives of R inflate to precisely the old projective summands. Old modules have the same projective resolutions and degrees of Ext after inflation.

For i≠j, Hom(Pᵢ,Pⱼ)=0. For every n≥1 the defining sequence gives

    Extⁿ_Γ(qᵢ,Pⱼ) ≅ Extⁿ⁻¹_R(Uᵢ,Uⱼ).

For the same-index projective the formula is

    Ext¹_Γ(qᵢ,Pᵢ) ≅ End_R(Uᵢ)/k·1,
    Extⁿ_Γ(qᵢ,Pᵢ) ≅ Extⁿ⁻¹_R(Uᵢ,Uᵢ)                      (n≥2).

For every old projective Q and n≥1 one similarly gets Extⁿ_Γ(qᵢ,i₀Q)=Extⁿ⁻¹_R(Uᵢ,Q). Tensor projective resolutions over k. The ordinary Künneth formula and Section 1 give the prescribed dᵢⱼ(n) for distinct indices. On the same-index column the dimensions for n≥2 are

    aᵢ pᵐ binomial(n+m−2,m−1)         for the group construction,
    2aᵢ                                for the exterior construction.

The degree-one dimensions are aᵢpᵐ−1 and 2aᵢ−1 respectively. Extᵗ_R(Uᵢ,R) vanishes for t>D, because F is Frobenius and C has global dimension D. Therefore every old regular target vanishes for n>D+1. The infinite diagonal forces pd_Γ qᵢ=∞. Ordinary Ext among the qᵢ has the stated value because all targets qⱼ are injective.

### 4. Why no singular morphisms run between distinct labels

The functor S(R)→S(Γ) on singularity categories is an equivalence. Every map from a new projective into an old module is zero. Thus on old modules, maps modulo projectives and their syzygies agree on both sides. Stabilization under syzygy gives full faithfulness. A minimal projective cover is an isomorphism on each source component, so its kernel is old; this gives essential surjectivity. The triangle of the short sequence identifies qᵢ with i₀Uᵢ[1].

Take C-projectives B,B′. A complete projective resolution of Mᵢ over the Frobenius algebra F tensored over k with B gives a complete projective resolution of B⊗Mᵢ over R. In every integer shift, the singular Hom from B⊗Mᵢ to B′⊗Mⱼ is Hom_C(B,B′) tensored with the Tate Ext from Mᵢ to Mⱼ. This follows by applying Hom to the complete resolution; it computes singular Hom for its Gorenstein-projective source and target. When i≠j the result is zero by Section 1. Finite projective resolutions of Vᵢ and Vⱼ express Uᵢ and Uⱼ by successive triangles from such modules, and long exact sequences continue the vanishing to all shifts between the labels.

The classes in Ext_R(Uᵢ,Uⱼ) that supply the finite off-diagonal regular groups all die in S(R). The infinite regular summand Pᵢ is present even when every prescribed dᵢⱼ is zero. A mark with bounded Ext to the entire regular algebra has the equivalent-strength requirement explained in [the fixed-field criterion](2026-12-06-181747-ext-finite-frobenius-modules-and-finite-regular-tests-over-a-fixed-field.md).
