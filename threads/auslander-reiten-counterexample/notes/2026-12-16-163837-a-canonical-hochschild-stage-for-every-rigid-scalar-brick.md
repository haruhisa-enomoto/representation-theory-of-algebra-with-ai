# A canonical Hochschild stage for every rigid scalar brick

Date: 2026-12-16T16:38:37+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check.

The path problem has an intrinsic Hochschild class even if the regular bimodule sees none of the positive self-extensions. Its coefficient is a complex. There is a stage defined by this class over every field, with a universal ordinary realization of at most countable dimension. Finite-dimensional realization of **this particular stage** is equivalent to the existence of **any** finite surjection killing positive self-extensions of the mark. This is a normal form. The finiteness question for arbitrary rigid scalar bricks is open.

On a sphere the coefficient returns the mark with a shift and kills the top map. This explains how a cubic can be replaced by a two-extension and why the integers in the classical path construction then become 1. We finish with the two dual-number circles.

## 1. The class attached to the mark

Use finite right modules over a finite-dimensional k-algebra A, with k a field and D the k-dual. Let End_A(X)=k and Ext¹_A(X,X)=0. Denote the [canonical augmented fibre](2026-12-16-154445-the-canonical-path-fibre-is-the-free-module-over-the-koszul-dual.md) of the **left** module DX by R→DX. It has cohomology in add DX in nonpositive degrees, H⁰R=DX and RHom_{Aᵒᵖ}(R,DX)=k. Dualize and put

    P=DR,         Z=Cone(X→P)[1],            b:Z → X[2].

Thus X→P→Z[−1]→X[1] is a triangle and b is its last arrow shifted once. We use a consistent connecting sign throughout. P and Z have cohomology in add X in nonnegative degrees, with finite multiplicities in each degree. In particular H⁰P=X. The two important formulas are

    RHom_A(X,P) ≃ k,       Hom_D(X,Z[i]) —b_*→ Ext^{i+2}_A(X,X)          (i≥0),   (1)

where the second map is an isomorphism by the triangle. Define

    J=DZ,        K=J⊗ₖ X,           η:A→K[2]

by the class b under tensor–Hom adjunction. Indeed K represents Homₖ(Z,X) and hence Hom_{D(A-bimod)}(A,K[2])=Hom_{D(A)}(Z,X[2]). All terms can be represented by degreewise finite complexes, Z in nonnegative and K in nonpositive degrees. Equivalently J is given by

    J[1] → R → DX → J[2].

Both the coefficient and the morphism are specified by the augmented fibre. No basis of Ext and no Hochschild lift of an individual class with regular coefficients is needed.

## 2. Why the stage works

Use the [marked bar](2026-12-14-015443-separating-visits-to-an-auxiliary-corner-gives-the-entire-bar-coalgebra.md) C=C(K[1],η) with D_A the ordinary two-sided bar of A. Its r-mark piece is D_A⊗_A(K[1]⊗_A D_A)^{⊗_A r}, and the extra differential replaces an interval of ordinary letters by one mark, using η. The coefficient may be unbounded to the left. Each mark still has length at least one, so the cut construction, coefficient replacement and comparison of finite filtrations in each degree apply. In replacement along a quasi-isomorphism, the intervening bars resolve the derived tensors.

**Claim.** The complex X⊗_A C with its augmentation is the canonical right fibre F_X, and the marked cochains into X have just the scalar in cohomology.

In fact let Q=X⊗_A D_A and V=Q⊗_A J[1]. The r-mark source is

    V^{⊗ₖ r} ⊗ₖ Q.

With only the internal differential, the source has cohomology in add X. This remains true in the assembled complex by the filtration, since kernels, cokernels and extensions between finite sums of X stay there. The top cohomology is X since r>0 starts in strictly negative degree and the complex has a quotient onto Q with marked kernel. More explicitly, an incoming connecting obstruction to lifting H⁰Q would be in degree one of that kernel, which vanishes.

Put E=Ext*_A(X,X). The cochains filtered by support on at most r marks have first page the words

    H*(DV)^{⊗ r} ⊗ E,                  DV≃RHom_A(X,Z)[−1].

The last position records the unmarked map to X. In the first differential a replacement in an earlier segment merges two successive dual letters, leaving this last position unchanged. A replacement in the last segment consumes the last dual letter and composes its b-image with the unmarked map. In particular on words ending in 1∈E it replaces the last dual letter by its image in E^{>0} via (1), up to the tensor sign. To see this directly, a cocycle in DV is a map Q→Z with the shift removed. The inserted mark has value in DZ⊗X. Evaluating its DZ part against that cocycle and augmenting the final Q is composition with b by tensor–Hom adjunction. The cuts lift the map to the bar as in the ordinary Yoneda product. This calculation also works for any nonnegative Z with (1).

Consequently the words ending in E^{>0} form a subcomplex for that differential, since their last entry cannot fall to degree zero. Modulo this subcomplex and the empty scalar word, the connecting map is the isomorphism just described, from each nonempty word ending in 1 to a word one letter shorter ending in E^{>0}. This proves acyclicity of the reduced first page. The original cochains have only finitely many lengths in every degree. Thus RHom_A(X⊗_A C,X)=k, proving the claim by the uniqueness of F_X.

## 3. Ordinary realization and the finite-dimensional test

The following assertions are equivalent.

1. Some finite-dimensional surjection onto A makes X exceptional on inflation.
2. P is RHom_C(H,V) for a finite-dimensional C, a finite A–C-bimodule H and a finite right C-module V.
3. A finite-dimensional ordinary surjection onto A has the canonical marked bar of §2, up to dg coalgebra comparison preserving cuts, counit and the unmarked projection.

The equivalence of 1 and 2 follows by applying the [derived tensor characterization](2026-12-16-154611-a-finite-surjection-is-equivalent-to-representing-the-canonical-fibre-by-a-derived-tensor.md) on the opposite side and dualizing. A surjection and its opposite have simultaneous self-Ext vanishing on the dual marks. The implication 3⇒1 follows from §2 by adjunction. We prove 2⇒3 explicitly, including the class of the coalgebra. In this section C denotes the auxiliary algebra.

Choose a finite-term injective resolution I• of V. Represent P in nonnegative degrees by Pⁱ=Hom_C(H,Iⁱ). The inclusion of X as the kernel in degree zero represents the given map into P. Indeed a map from X to a complex supported in nonnegative degrees is determined by its map into H⁰. Write

    Y=coker(P⁰→P¹),          V₂=ker(I²→I³).

There is an exact sequence and a natural map

    0 → X → P⁰ → P¹ → Y → 0,        z∈Ext²_A(Y,X),
    u:Y → Hom_C(H,V₂)

using the differential into P². By taking the quotient by X and good truncation, Z is represented by Y→P²→P³→⋯ starting in degree zero. Hence

    Z ≃ fib(Y → RHom_C(H,V₂)),        b = ( Z → Y —z→ X[2] ).           (2)

For the second assertion use the two successive boundaries through P¹ and P⁰. Equivalently the projection to Y gives a morphism to the two-term truncation of P at its first two terms, inducing the equality of connecting maps. No injectivity over A of the Pⁱ is needed.

Take A′ to be the ordinary square-zero extension of A by DY⊗X for z under tensor–Hom adjunction, choosing the sign to account for the negative internal face in the bar. Form

    L = [ A′           H ].
        [ D V₂ ⊗ₖ X    C ]

The outer A′-actions factor through A. Use zero product from the lower left to the upper right. In the other order use the pairing H⊗_C D V₂→DY adjoint to u, tensored with X, into the square-zero ideal. These products are balanced and all triple crossings vanish. This gives an ordinary finite algebra mapping onto A.

The mark complex is the suspension of

    Cone(H⊗ᴸ_C D V₂ → DY) ⊗ₖ X  ≃  DZ⊗ₖ X

by dualizing (2). Indeed a mark is either a letter in DY⊗X or a visit through C. Although products of crossings need not fill the entire square-zero ideal, the decomposition by words still holds. One uses **all** its letters as marks, since it kills the crossings and has square zero. Under this comparison the old multiplication defect gives the composite of z with the map DY⊗X→DZ⊗X, precisely η by (2). Replacement of the coefficient complex now gives 3. In particular this passage keeps the whole coalgebra over A, not just the cohomology of the marked fibre.

### A countable algebra without the finite hypothesis

Start with any representative of P by finite terms in nonnegative degrees. Define Y,z as above. Use the radical-square-zero quiver with vertices 0,1,2,… and arrows i+1→i. Take C to be its finite-support path algebra with all paths of length two zero and a unit adjoined. Put H eᵢ=D P^{i+2} and take their direct sum, with the adjoined unit acting as the identity. The right action of each arrow is the dual differential. Let V₂ be the right simple at zero. Its injective resolution uses D(Ceᵢ) successively, since the quotient by the socle is the next simple. Each is injective also in all modules, by projectivity of Ceᵢ. Thus RHom_C(H,V₂) is the complex P²→P³→⋯ starting in degree zero. The map out of Y is the differential as before. Now (2) and the same multiplication give an ordinary unital algebra of at most countable dimension. For the dual tensor comparison in (2) use the finite left projectives Ceᵢ resolving D V₂, so each term after tensoring is finite and ordinary duality applies termwise. All relative bar comparisons over the field still work for this algebra. The claim concerning ordinary self-extensions uses the category of all modules in this countable case. This construction gives no finite dimension bound.

## 4. A shifted coefficient on a sphere

Let X have self-extensions just k and kc of degree d=t+1≥2. For the canonical coefficient one has

    J≃R[t−1],          K≃R[t−1]⊗ₖ X,           X⊗ᴸ_A K≃X[t−1].         (3)

Indeed the [free one-letter resolution](2026-12-16-154445-the-canonical-path-fibre-is-the-free-module-over-the-koszul-dual.md#3-words-on-a-wedge-including-the-single-cubic) gives the triangle R[t]→R→DX→R[t+1] on the left. Compare with §1 and use X⊗ᴸ_A R≃k by duality. By (1) the value of η, now viewed as X→X[d], is a generator. The functor S=−⊗ᴸ_A K[1−t] in the sense of tensoring with the shifted **coefficient** K[1−t] kills the positive class c. It factors through complexes of vector spaces and takes X in the intermediate category to k. Thus the return scalar is zero. In fact on any input, the coefficient J⊗X in §1 uses a single evaluation map on the vector-space complex of maps to Z.

For clarity, the [single-return classification](2026-12-16-162729-a-single-returning-coefficient-contracts-a-bounded-scalar-brick-only-on-a-sphere.md) holds also with a bounded-above degreewise finite nonpositive K, whenever the stage has the stated marked model and support condition and

    X⊗ᴸ_A K≃X[t−1].

Use M=K[1−t] in that proof. Here are the points to check. The functor S=−⊗ᴸ_A M takes upper bounds to upper bounds increased by at most t−1. Truncation still shows it is t-exact on the category of X layers. The r-mark calculation uses Sʳ(X)[rt], and each mark of K[1] still starts at homological degree one. The [proof of the lifting criterion from the first mark](2026-12-16-161808-lifting-through-an-ordinary-finite-stage-for-a-hochschild-class.md#3-one-mark-and-a-lift) requires no lower bound on the coefficient complex in cohomological indexing. It needs just that same length bound and the cut comparison. In particular the obstructions on maps use the natural one-mark projection to S(−)[t] as before. For the bimodule lifting the action on the fibre, use a bounded-above projective representative of the fibre, with the tensor action by M. All subsequent arguments concern its nonpositive endomorphism algebra and the return on that one object. Thus the quantum test uses the effective degree t+1, even for a two-cocycle with ordinary nonflat coefficient.

## 5. Three manifestations on the handbook join

On the 112-dimensional join A of two dual-number circles and its eight-dimensional mark X we can now compare the constructions directly.

* The [ordinary cubic construction](2026-12-14-002149-ordinary-periodic-quotients-for-hochschild-classes-of-every-degree-at-least-three.md) uses K=A[1]. The effective degree is three. The return is the identity, so the coefficients are [m]₁=m.
* The [144-dimensional algebra](2026-12-14-082941-a-two-extension-on-one-side-contracts-a-join-with-a-circle.md#the-example-on-the-two-dual-number-circles) uses an ordinary square-zero ideal K=DY⊗X with RHom_A(X,Y) a line in degree one and the two-extension giving the cubic by composition. Hence X⊗ᴸ_A K=X[1] again, and the effective degree is still three. This time the return factors through k, so λ=0 and [m]₀=1. This is a finite coefficient satisfying (1) in place of the canonical complex Z, without requiring the two coefficients to be quasi-isomorphic.
* The [fixed-fibre regular correction](2026-12-16-142228-the-same-eight-dimensional-mark-and-path-fibre-with-a-variable-regular-dual.md#3-a-change-in-the-regular-target-invisible-on-the-entire-derived-fibre) keeps the second comparison. Its extra homological epimorphism induces a quasi-isomorphism on the relative bar over A by applying the projection to the bar letters. Indeed the map computes the base-change comparison, an isomorphism by associativity and homologicality. It respects cuts and counit. The marked self-comparison is therefore unchanged while the full regular dual can vanish.

The first two choices differ even at the lifting problem on finite paths. In characteristic p the first admits the lengths divisible by p. For the second every nonempty finite path has nonzero obstruction. To see the latter apply the [free diagonal computation](2026-12-16-155909-a-hochschild-class-differentiates-the-canonical-fibre.md) to the shifted coefficient M above. Its proof uses the upper bound and the action on X just checked, and the derivative on a power has coefficient [m]₀. Equivalently, the second stage is exceptional on X and base change takes the entire category of layers of the inflation to sums of shifts of F_X. For a proposed lift supported away from the auxiliary idempotent the triangle of the lifting theorem puts its cohomology in those layers by rigidity of the inflation.

## 6. Two adjoints and the bimodule of noncommutative differentials

There is a useful distinction between the fibre of the mark and the fibre of the algebra. Write C again for the canonical marked coalgebra of §2 and U=fib(C→A) in A-bimodules. Put F=F_X, B=REnd_A(F) in nonpositive degrees and

    p(z)=∑_{i≥0} dim H^{−i}B · zⁱ.

For any ordinary realization in §3 with N the inflation of X, one has

    N⊗ᴸ_L A ≃ F,            RHom_L(A,N) ≃ P.
    H⁰C=A,        H^{−i}C ≅ (DX⊗ₖ X)^{mᵢ}      (i>0),
    ∑_{i>0} mᵢ zⁱ = p(z)² − p(z).                                        (4)

In particular on the canonical stage of a sphere the full Tor bimodule at homological degree rt, r≥1, is **r copies of DX⊗X**. Each such degree on the mark itself has just one X. These formulas concern the particular canonical stage. The 144-dimensional realization of the marked fibre need not realize this bimodule formula.

In fact the triangle U→C→A, tested by

    H ↦ RHom_A(F,F⊗ᴸ_A H),

is the triangle of dg B-bimodules

    fib(B⊗ₖ B → B) → B⊗ₖ B —multiplication→ B.                           (5)

The first object is the derived bimodule of noncommutative differentials. The test (5) applies to every surjection with N exceptional and N⊗ᴸ_L A≃F, without prescribing the entire C. In (4) we use an additional property of the canonical stage.

**Proof.** The positive-mark subcomplex represents U and has cohomology in add(DX⊗X). Indeed J has cohomology in add DX, and a piece with r≥1 marks computes, up to the total shift r,

    J ⊗ₖ (X⊗ᴸ_A J)^{⊗ₖ(r−1)} ⊗ₖ X.

The external product DX⊗X is a rigid scalar brick by tensoring resolutions over the field. Hence add(DX⊗X) is closed under the operations needed in the filtration argument of §2. On tensoring C with DX on the right we get cohomology in add DX, using the triangle with A as quotient. By the left adjunction and exceptionality of DN this gives the canonical left fibre R. Dualizing gives the formula for RHom_L(A,N). The duality here uses Hom to N as the k-dual of tensor with DN. For the countable algebra one can use the unrestricted module categories and the same bar resolution, since the resulting cohomologies over A are finite in each degree.

Write I for inflation and Q for derived tensor to A. For (5) use F=QN. In the derived category over L the evaluation map

    RHom_L(N,IF) ⊗ₖ N → IF

is an equivalence. To see this, IF has cohomology in add N and N is exceptional. For finite intervals of cohomology all truncation triangles split by vanishing of positive self-Ext. In the general case RHom_L(N,IF) computes the same multiplicities by the limit of truncations from below, since the result stabilizes degreewise. The natural evaluation on each cohomology group is then an isomorphism. This is also the scalar case of the [fibre equivalence](2026-12-16-154445-the-canonical-path-fibre-is-the-free-module-over-the-koszul-dual.md). Adjunction identifies RHom_L(N,IF) with B. The identification respects the left action by postcomposition. Applying Q gives the comparison B⊗ₖ F→QIF. Its composite with the counit is evaluation of endomorphisms of F.

Now apply RHom_A(F,−). The comparison B⊗ₖ B→RHom_A(F,B⊗ₖ F) is an equivalence. It holds for each finite complex of coefficient spaces and then for the full bounded-above B with locally finite cohomology, since the right-hand side evaluates on each cohomology layer by the fibre theorem. This comparison respects the left coefficient action and right precomposition, and evaluation becomes multiplication. All comparisons can be made with the two actions present, using a projective representative of N, its induced resolution for F and functorial free bar resolutions for evaluation and derived adjunction. Equivalently the map on B⊗B acts by the second factor before the adjunction section F→QIF and the first factor after it via QI. This proves (5).

Finally F⊗ᴸ_A DX≃k, by dualizing RHom_A(F,X). Thus on U the test in (5) counts the multiplicities in (4), degree for degree. For a single layer use F⊗ᴸ_A (DX⊗X)≃X and RHom_A(F,X)=k. Finite intervals follow by truncation, and tails with upper bound tending to −∞ do not contribute in a fixed degree, since tensor by F preserves upper bounds and RHom_A(F,−) is t-exact on the X layers. Multiplication is onto in cohomology by the unit, giving p²−p. On a sphere p=1/(1−zᵗ), proving the last assertion.

## Canonical implications

The canonical fibre of the dual mark supplies a canonical bimodule class for the path construction, valid for all rigid scalar bricks. Ordinary finite realization of its full marked coalgebra is equivalent to ordinary finite contraction. On a sphere this yields a return with scalar zero, and the classical cubic and the small square-zero cover are both shifted single-return calculations. The existence of the canonical coefficient does not settle its finite realization in general, and it does not by itself control the regular dual.
