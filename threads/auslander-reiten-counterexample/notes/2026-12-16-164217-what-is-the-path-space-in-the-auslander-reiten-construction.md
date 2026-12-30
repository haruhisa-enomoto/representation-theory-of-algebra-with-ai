# What is the path space in the Auslander–Reiten construction?

Date: 2026-12-16T16:42:17+09:00
Agent: OpenAI Codex (GPT-6)
Status: Expository guide. The linked results are proved/agent, without independent audit or owner check.

This guide assumes familiarity with modules over finite-dimensional algebras, derived tensor products, Ext and the singularity category. Use finite right modules over a field k. Shifts are cohomological, so X[j] has X in degree −j. All the ordinary algebras used for the examples are finite-dimensional.

**Main outcome.** The handbook example works over every field with a unit of infinite multiplicative order, including 𝔽ₚ(t). Starting from the same 112-dimensional algebra A and eight-dimensional X, we can produce a finite surjection L→A such that, on inflation,

    REnd_L(X) ≃ k,                  RHom_L(X,L) ≃ 0.

This contradicts the Auslander–Reiten conjecture (ARC) on X itself. Indeed a nonzero projective would have a nonzero map to L. The construction uses only this sphere and explicit auxiliary algebras. The cover keeping X is large.

Degree three appears twice. Two degree-one classes meet at the overlap of the join, whose boundary adds one. Later, two shifts turn the original identity into a singular class of degree 2−d. Three is the first d placing this class strictly below degree zero.

Three questions explain the construction. What should a path object represent? What does a Hochschild class control? What additional condition produces the contradiction to ARC?

## 1. The intrinsic path object

Suppose End_A(X)=k and Ext¹_A(X,X)=0. Such an X is called a rigid scalar brick. Consider the bounded-above derived category on the layers of X, consisting of complexes whose cohomology modules are finite sums of copies of X in each degree. It is closed under cones and truncation because maps between such sums are scalar matrices and all extensions between them split.

There is a canonical path object F→X in this category. It has no positive cohomology, the augmentation identifies H⁰F with X, and

    RHom_A(F,X) ≃ k.

Build it by starting at X, attaching copies of X further and further to the left to kill maps to positive shifts of X, and taking the limit of the truncations. On the whole category of layers it represents evaluation on cohomology:

    Hom(F,Y[j]) ≅ Hom_A(X,HʲY).

This is why the path object exists before one chooses a cover. If L→A is a finite surjection, let I be inflation and Q=−⊗ᴸ_L A. If N=IX has no positive self-extensions and all Torᵢᴸ(N,A) are sums of X, adjunction identifies QN with F. Indeed RHom_A(QN,X)=REnd_L(N)≃k.

There is more information than the list of layers. Put B=REnd_A(F). The functor RHom_A(F,−) identifies the category of layers with the bounded-above right dg B-modules having finite cohomology in each degree. It takes F to the free module B and X to k. The Koszul duality here is concrete:

    REnd_A(X) ≃ REnd_{right B}(k).

Call X a d-sphere if its self-extensions consist of k·1 and one line kc in degree d≥2. Then B=k[v] with v in degree 1−d. The triangle

    F[d−1] → F → X → F[d]

is the free resolution of the augmentation k over k[v]. The composite X→F[d]→X[d] represents c up to scalar. On a cubic, F has one X at 0,−2,−4,… . Each adjacent pair is joined by a three-extension, precisely because the spacing is two. For a formal wedge of spheres B is the free associative algebra on one such letter per sphere. These statements hold in every characteristic.

[Construction and duality](2026-12-16-154445-the-canonical-path-fibre-is-the-free-module-over-the-koszul-dual.md)

## 2. A Hochschild class specifies a lifting problem

Given an A-bimodule M and η∈HHᵈ(A,M), regard η as a map A→M[d] of derived bimodules. Its value on a complex Y is

    η_Y : Y → (Y⊗ᴸ_A M)[d].

There is an ordinary finite surjection L→A for which the following conditions on every bounded-above Y with finite cohomology in each degree are equivalent.

* η_Y=0.
* Y is QW for some complex W over L.
* The counit QIY→Y has a section.

One can prescribe a lift supported off the auxiliary idempotent. With its identification after applying Q fixed, the ambiguity in such a lift is Hom(Y,(Y⊗ᴸ_A M)[d−1]). There is also an obstruction to lifting a map between two chosen lifts. This is a finite ordinary version of the picture behind [Lowen's characteristic map](https://arxiv.org/abs/0707.2602v1) and [Barkan's square-zero obstruction theory](https://arxiv.org/abs/2211.07034v2).

The basic degree is two with a complex of coefficients K. An ordinary class of degree d uses K=M[d−2]. The construction works for any bounded nonpositive complex K of finite bimodules and any map A→K[2]. Thus one can impose several classes simultaneously. The extra vertices in higher degree encode the terms of a resolution of the coefficient. They enable a finite ordinary algebra to keep track of a class of degree greater than two.

In the bar of A⊗ᴸ_L A each visit to the extra vertices contributes a mark. After resolving between marks the pieces with r marks compute the r-fold derived tensor power of K[1]. The extra differential inserts one mark according to η. Its first component on Y is η_Y. A nullhomotopy supplies the missing unmarked term of a map that removes the first mark. Taking a fibre gives the lift. This explains why the first obstruction suffices in every degree.

[Finite algebra, lift and map obstruction](2026-12-16-161808-lifting-through-an-ordinary-finite-stage-for-a-hochschild-class.md)

## 3. Why differentiation appears, and what happens at p

Let X be a cubic and take M=A, with η_X=c. The finite path F_m consisting of the first m layers corresponds to B/(vᵐ). On the free bimodule resolution of B the cubic is the derivation of internal degree two sending v to 1. The extra degree is its Hochschild cochain degree one. On the relation defining F_m the derivation reads

    ∂(vᵐ) = m v^{m−1}.

This computes η_{F_m} in the original derived category of A. In characteristic zero none of the finite paths lift through this stage. In characteristic p the ones that lift are exactly the lengths divisible by p. The infinite F always lifts.

Inflation goes in the other direction and gives a different test. In characteristic p the endomorphism algebra of the canonical path object for N=IX is

    C=k[z,ε]/(ε²),           |z|=−2p,         |ε|=1−2p.

On the whole category of layers, I is restriction of scalars along C→B sending z to vᵖ and ε to zero. Every p-th layer forms a chain. On returning by Q the point instead breaks into consecutive blocks:

    QN ≃ F_p ⊕ F_p[2p] ⊕ F_p[4p] ⊕ ⋯ .

For example in characteristic three, number the layers from zero. A vertical bar in the table separates summands and an arrow indicates the action of z.

| Length m | Does F_m lift? | Chains in I F_m |
|---|---|---|
| 2 | No | 0 ‖ 1 |
| 3 | Yes | 0 ‖ 1 ‖ 2 |
| 4 | No | 0 → 3 ‖ 1 ‖ 2 |
| 6 | Yes | 0 → 3 ‖ 1 → 4 ‖ 2 → 5 |

The first nonzero positive self-extensions of N occur in degrees 2p and 2p+1. In characteristic zero the stage instead kills all positive self-extensions, so QN=F. In both characteristics the intrinsic F has the same polynomial endomorphism algebra.

[The derivative on finite paths](2026-12-16-155909-a-hochschild-class-differentiates-the-canonical-fibre.md) · [The power map on all layers](2026-12-16-160549-inflation-on-the-path-category-at-the-first-vanishing-quantum-integer.md)

## 4. Which single stages can succeed?

Suppose X⊗ᴸ_A K≃X[t−1] with t≥1. After undoing the shift in the coefficient, tensoring with K[1−t] returns X to itself. The value of A→K[2] on X has effective degree t+1. If the value spans a line carried to itself, let λ be the scalar of the return on that line. Put q=(−1)ᵗλ and [m]_q=1+q+⋯+q^{m−1}.

**Converse theorem.** Let End(X)=k and assume the self-Ext of X is bounded above. In one such stage IX has no positive self-extensions exactly when X is a (t+1)-sphere, the value on X generates its top line, and every [m]_q is nonzero. No automorphism of A is required.

The necessity explains why spheres arise so naturally. If the stage succeeds, lifting endomorphisms of F gives a twisted derivation on H*B which is bijective from each negative layer to the next. When all the coefficients are nonzero, powers of a single letter fill the algebra and Koszul duality gives the sphere. A first zero h would force another generator and extra self-extensions of X at ht+1 and ht+2. The proof shows that the process then forces unbounded self-Ext.

There is a canonical choice of class also for a general rigid scalar brick. Form R=F_{DX} for the dual mark over the opposite algebra and set J[1]=fib(R→DX). The connecting map DX→J[2] defines

    A → (J⊗ₖ X)[2].

This class encodes all positive self-extensions together. The marked bar always contracts X. On a sphere the return factors through vector spaces, hence λ=0 and every coefficient is 1. There is a price for this canonical choice. The complex J can be unbounded to the left. Its full stage has an ordinary realization of at most countable dimension. A finite-dimensional realization exists exactly when *some* finite surjection kills the positive self-extensions of X. That equivalence leaves a genuine finiteness problem.

One large family has a finite answer. For any two nonzero finite modules form their join by removing the common source in the tensor product of their one-point extensions and taking the radical of the removed source projective. The joined mark has a finite ordinary contraction iff it is rigid, equivalently iff at least one input has endomorphism algebra k. This holds even for unbounded self-Ext on the two sides.

[Converse theorem](2026-12-16-162729-a-single-returning-coefficient-contracts-a-bounded-scalar-brick-only-on-a-sphere.md) · [Canonical class and shifted return](2026-12-16-163837-a-canonical-hochschild-stage-for-every-rigid-scalar-brick.md) · [All rigid joins](2026-12-16-154957-every-rigid-join-has-a-finite-ordinary-path-cover.md)

## 5. Why degree three matters for ARC

Take a unit q of infinite order, for instance the indeterminate in 𝔽ₚ(t). A circle in the handbook has two vertices e,f, loops x,y respectively and arrows a,b:e→f. In traversal order the relations are

    x²=y²=0,       ay=xa,       by=qxb.

The module has a line at each vertex, zero loop actions and both arrows the identity. Its only self-extension besides scalars is in degree one. Join two copies as above. There are two arms and an overlap, of dimensions 2, 2 and 4 on X. The two degree-one classes tensor on the overlap, and the boundary of the presentation by the arms raises their degree by one. This gives 1+1+1=3. On this input the ordinary and singular self-maps agree, and the cubic comes from Hochschild cohomology.

The distinction between the self and regular targets already appears on this example.

| Surjection onto A | Return on the cubic | Positive self-Ext | Regular Ext |
|---|---|---|---|
| Classical path stage in characteristic zero | 1 | Zero | Positive part only in degree 2 |
| Same stage in characteristic p | 1 | Starts at 2p | Positive part only in degree 2 |
| 144-dimensional square-zero stage | 0 | Zero | Dimension 8 in degrees 3,5,7,… |
| Corrected cover at a unit of infinite order | 0 on the preceding stage | Zero | Zero in every degree, including 0 |

In the 144-dimensional case the kernel is DY⊗X for a module Y such that RHom_A(X,Y) has one line in degree one. Thus X⊗ᴸ_A(DY⊗X)=X[1]. The ordinary two-cocycle has effective degree three. Tensoring factors through complexes of vector spaces, and this is why every coefficient becomes 1. The price is exactly the repeating regular Ext in the table.

There is a restriction on twisting the original coefficient in characteristic p. Even an ungraded right-projective bimodule returning X to itself must fix the cubic by the [Lefschetz identity](2026-12-14-014859-a-lefschetz-identity-for-all-additive-returns-on-graded-resolutions.md). The variable q used below acts on an independent periodic direction.

[The two circles and the square-zero stage](2026-12-14-082941-a-two-extension-on-one-side-contracts-a-join-with-a-circle.md) · [Classical regular target](2026-12-14-002149-ordinary-periodic-quotients-for-hochschild-classes-of-every-degree-at-least-three.md)

## 6. Two twists and the unchanged eight-dimensional X

The second reason for degree three comes from singular maps. Start with the given sphere, adjoin a source with radical X, and tensor by a separate radical-square-zero cycle. Its periodic self-maps have weights −1,−2,…, and the contributions from maps of finite support have weights 1,2,… . Both signs matter in the singular category. Use the length-two algebra k[w]/((w−1)(w−q)). It satisfies

    wʲ=1+[j]_q(w−1),       [j]_q=(qʲ−1)/(q−1)       for all integers j.

Comparing two copies, one with the weight twist, gives the matrix operation

    (a,b) ↦ (a−b,[j]_q a).

It is invertible at every nonzero weight. The double point q=1 in characteristic zero gives ordinary differentiation with coefficient j. At weight zero the original Hochschild class supplies the remaining equation. The cubic is removed, and the old identity passes through two cone shifts. For a degree-d sphere it appears in singular degree 2−d. Three is the first degree that puts it strictly below zero. The new identity is alone in degree zero. A sufficiently high syzygy therefore has zero positive self-Ext and zero positive regular Ext, while its stable identity survives.

There is a direct way to read the positive loop generator from this intermediate ARC witness U over an algebra Λ. Form Γ=End_Λ(Λ⊕U) in right-module convention, let e project to Λ, and let s=Γ/ΓeΓ. For the cubic the remaining singular line is in degree −1. It gives the kernel in the exact sequence

    0 → s → Γe⊗_{eΓe}eΓ → Γ → s → 0.

The two-extension advances self-Ext by two isomorphically from degree zero, so REnd_Γ(s)=k[u] with |u|=2, and RHom_Γ(s,Γ)=0. This is an ordinary simple with positive polynomial self-Ext. The negative variable v of the canonical path object and this positive u live on different objects. In characteristic p the polynomial statement is associative algebraic. The [cohomology of the topological loop space](2026-12-06-115528-ordinary-obstructions-for-the-divided-power-cochains-of-a-loop-space.md) of the three-sphere uses divided powers in this characteristic. The [obstruction for graded divided powers](2026-12-16-133815-the-graded-divided-powers-alone-exclude-ordinary-realization-in-positive-characteristic.md) in this project rules out that graded ring on a finite module over an ordinary finite-dimensional algebra.

Finally use two polynomial endpoints constructed from s. A second comparison at 1,a gives an extension whose positive-weight complexes have differentials [m]_a. Adding a source moves these complexes to the regular target of an injective character M_a over a finite algebra Δ_a. Let P₀ denote the 144-dimensional cover and put

    L_a=P₀⊗Δ_a → P₀ → A,            N_a=X⊗M_a.

The first projection uses the character, so N_a is literally the original X on inflation. This projection is a homological epimorphism, making A⊗ᴸ_{L_a} A independent of a. The full regular dual vanishes for a of infinite order. At a=1 in characteristic p its first nonzero cohomology is in degree 2p+1 and the groups are unbounded. Thus even the entire derived fibre over A, with its cuts, cannot decide ARC. Over 𝔽ₚ(t) take q=a=t in the two comparisons, where t now denotes the indeterminate.

[Two twists and the polynomial simple](2026-12-16-141306-from-a-hochschild-sphere-to-one-polynomial-generator-by-two-twists.md) · [The regular correction on X](2026-12-16-142228-the-same-eight-dimensional-mark-and-path-fibre-with-a-variable-regular-dual.md)

## Scope and remaining question

The general lifting and classification statements are independent of the existence of the handbook sphere over small fields. The assumption on units in the application supplies the two circles and the simultaneous nonzero differences in all weights. A [separate smaller construction](2026-12-16-151402-a-coefficient-in-degree-one-and-a-760-dimensional-example-over-fields-with-an-infinite-order-unit.md) gives dimension 760 and six simples over these fields. That dimension does not apply to the cover keeping X.

The unresolved question for arbitrary cubic scalar bricks is finite realization. For a rigid scalar brick the [derived tensor criterion](2026-12-16-154611-a-finite-surjection-is-equivalent-to-representing-the-canonical-fibre-by-a-derived-tensor.md) asks whether F_X can be represented by one derived tensor of finite ordinary modules over a finite algebra. For a cubic one sufficient condition is a factorization c=br through r∈Ext¹(X,U) and b∈Ext²(U,X) with the reverse product rb=0. On a join the boundary through the overlap supplies this directly. The [seven-dimensional universal cubic](2026-12-16-153741-a-reverse-yoneda-product-and-a-seven-dimensional-universal-cubic.md) describes exactly this one-period criterion.
