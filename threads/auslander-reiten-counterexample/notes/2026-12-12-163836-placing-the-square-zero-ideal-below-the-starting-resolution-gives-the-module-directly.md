# A gap in the line gives the ordinary ARC module without a syzygy

Date: 2026-12-12T16:38:36+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

**Use the projective cell resolution of the starting mark itself as an ordinary module.** No resolution over the final algebra is needed. Shift each square-zero coefficient to the bottom of the line and place the resolution just above the coefficients. A degree-zero splitting over the base then respects the ideal automatically. This gives the Ext comparison in every positive degree for that module. The base may have arrows in degree zero.

**Correction to the shift prescription.** In [the finite-line proof, §4](2026-12-12-152303-a-finite-line-compares-high-ext-and-uses-the-dual-kernel-directly.md#4-two-copies-of-the-base-suffice-to-use-a-returning-kernel-directly), the regular-target term D₀ for a mark in copy zero is

    RHom_B(E₀,J₀₁) = RHom_B(E₀,(DK)[q]).

The output index of the coefficient must be zero. The stated check on W[p] uses the other index. Likewise in [the cyclic version, §5](2026-12-12-161842-only-the-two-ends-of-a-word-are-needed-at-bounded-height.md#5-size-and-ordinary-realization) the bound on maps from the initial mark must use its **incoming** coefficient. One can correct the earlier proofs by taking q large enough using the incoming term. All the finite bounds and both existence conclusions persist. Here we give a single placement working in every component and remove the final syzygy altogether.

## 1. The recipe

Let B be a finite nonpositive dg algebra and J a finite dg bimodule. Use left modules, cohomological grading, and [1] lowering degrees by one. Suppose V = J ⊗ᴸ_B − and a finite projective cell B-module P have the following properties. With Eₙ = VⁿP,

* all Eₙ are nonzero and perfect,
* RHom_B(Eₙ,P) vanishes for n > 0, and P has no positive self-maps,
* applying V gives isomorphisms on all graded maps Eₙ → B, with target on the other side V B.

The last condition follows from the returning counit by adjunction. A finite projective cell module here is built by a finite graded-split filtration with factors shifted summands of finite free modules. In particular the underlying graded module is projective, and mapping from P into an acyclic dg module gives an acyclic complex by the filtration.

Let b be the width of the support of P, namely the greatest occupied degree minus the least. Let w be that width for J. Choose an integer d such that

    B is in [−d,0],                    d ≥ 2w + b + 1.

Shift J to occupy [−d,−d+w] and P to occupy [−d+w,−d+w+b], using the same letters afterwards. These are translations of entire complexes. The hypotheses persist since the shifts on the two sides of each map comparison change compatibly. The two useful inequalities are

    sup J ≤ inf P,                      sup J + sup P < −d.               (1)

Take T = B ⋉ J with zero product on the ideal. Let Γ be the ordinary algebra of dg T-modules in layers −d through 0. Repeat every homogeneous entry a of T from layer i to i+|a| with its multiplication, and use the differential arrows δ from each layer to the next. Require

    δ² = 0,                     δ a = ∂a + (−1)^|a| a δ.

Impose these relations at every pair of retained outer endpoints, with paths through missing layers zero.

**The witness M is P with its differential acting by δ and the ideal acting by zero.** Its dimension is dim P. The algebra has dimension

    Σ_(t=0)^d (2(d−t)+1) dim T^(−t) ≤ (2d+1) dim B + (2w+1) dim J.         (2)

The assertion is Extⁱ_Γ(M,M ⊕ Γ) = 0 for every i > 0, with M of infinite projective dimension.

## 2. The degree gap and ordinary Ext

For any finite nonpositive T supported in these layers, let aⱼ be the layer idempotents. We use three facts.

* The top column Γa₀ represents T. Every other column is acyclic as a dg module.
* The injective D(aⱼΓ) is acyclic for j > −d, with D the field dual.
* Every finite acyclic module embeds into a finite sum of these acyclic injectives with acyclic cokernel.

For the first two, the [column and row bases](2026-12-12-152303-a-finite-line-compares-high-ext-and-uses-the-dual-kernel-directly.md#1-the-ordinary-algebra) work without any semisimplicity. Before the cut the normal forms are T ⊕ δT and T ⊕ Tδ. The rule gives a representation on the second space by left multiplication and the displayed differential rule, proving independence by evaluation at 1. Moving δ gives the first basis as well. In column j < 0 the pairs are a,δa for a in a basis of T^(i−j), −d ≤ i ≤ j. Indeed the uncut algebra has only degree 1 above zero, entirely T⁰δ = δT⁰, so returning from below the bottom removes just the δ term on the missing row. In column zero cutting above it kills all aδ and leaves T. In row j > −d the pairs are a,aδ for a in a basis of T^(j−l), j ≤ l ≤ 0, in columns l,l−1. These computations give (2) and the acyclicity assertions. For the third fact take coordinate functionals at every layer strictly above the bottom, giving maps to the corresponding injectives. They jointly detect the bottom layer too, since δ is injective there on any acyclic module. The cokernel is acyclic by exactness.

For any Γ-module X such that

    Ext¹_Γ(X,Z) = 0 for all acyclic Z,                                    (3)

the natural map

    Extⁿ_Γ(X,Y) → Hom_D(T)(X,Y[n])                                        (4)

is surjective for n = 0 and bijective for n > 0, for every finite Y. Here the right side uses the represented dg modules. Use connecting maps of short exact sequences for the comparison, equivalently totalize complexes of Γ-modules. Indeed (3) implies vanishing of all positive Ext into acyclic modules by the third fact, so such targets have the desired comparisons.

For Y simple at layer zero over H⁰T, (4) is bijective in all nonnegative degrees for **every** X. In degree zero both sides give maps from H⁰X to Y over H⁰T by the nonpositive t-structure. For higher degrees resolve X by projectives, whose positive maps to Y vanish on both sides by the first fact. For the same simple in layer j < 0 use the two adjacent copies with identity δ, acted on through T → H⁰T. This gives an exact sequence

    0 → S_(j+1) → Zⱼ → Sⱼ → 0

with Zⱼ acyclic. The connecting maps to the next layer are isomorphisms in positive degrees and surjective in degree zero by (3). They are isomorphisms in the derived category. This proves the two assertions by descending induction.

These targets suffice. In a simple Γ-module the lowest occupied layer generates, so there can only be that layer and the one immediately above it. If both occur, δ is injective in the lowest layer since a nonzero vector killed by δ generates a submodule missing the upper layer. It is surjective to the upper layer since all degree-one operators are in δT⁰. Such a simple is acyclic. A simple on just one layer is over H⁰T by the Leibniz rule. Finally surjectivity in degree zero and bijectivity in positive degrees pass to extensions in the target by the long exact sequences. This proves (4).

Now check (3) for M. For an extension of M by an acyclic Z choose a graded B-linear section σ by projectivity of the underlying graded P. It is already T-linear on graded modules. Indeed the ideal kills its image by the second inequality of (1). The error δσ−σδ is a degree-one cycle in Hom_B(P,Z), with Z restricted to B. That complex is acyclic. Correct σ by a degree-zero graded B-map into Z to make it a chain map. The same inequality makes the correction T-linear. This splits the extension and proves (3).

## 3. The two derived targets

For completeness let I mean inflation from B to T. There are triangles

    I E_(n+1) → T ⊗ᴸ_B Eₙ → I Eₙ → I E_(n+1)[1].                          (5)

They follow by resolving Eₙ and using the ideal sequence. All Eₙ are nonpositive since B,J,P are nonpositive. Applying maps to IP gives RHom_T(IP,IP) ≃ RHom_B(P,P). Indeed the induced terms for n > 0 have zero maps to IP in every degree by adjunction. The remaining term after iteration uses I Eₙ[n] up to a fixed shift, and gives zero in any fixed degree for large n by nonpositivity and boundedness below of IP.

For the regular module let

    Aₙ = RHom_B(Eₙ,B),       Cₙ = RHom_B(Eₙ,J),       Lₙ = RHom_T(I Eₙ,T).

Applying maps into T to (5) gives Lₙ → Aₙ ⊕ Cₙ → L_(n+1) → Lₙ[1]. Inflation followed by IJ → T splits the projection to Cₙ. The middle arrow kills Cₙ since J² = 0. It takes Aₙ isomorphically to the indicated section of C_(n+1), by applying V and using the assumed map comparison. This can be read by restricting an induced map to the ideal. Splitting the sections gives Lₙ/Cₙ ≃ (L_(n+1)/C_(n+1))[−1]. The Lₙ are bounded below uniformly by the lower bound of T. Iteration gives

    RHom_T(IP,T) ≃ RHom_B(P,J) ≃ Hom_B(P,J).

This is nonpositive by the first inequality of (1). Formula (4) and the column calculation now prove both ordinary vanishings.

Finally B ⊗ᴸ_T IP has Eₙ[n] as summands for every n. Indeed applying B ⊗ᴸ_T − to (5) splits off Eₙ by the natural map back to Eₙ induced by the B-action. The complementary term is the next one shifted by [1]. This contradicts boundedness for a perfect T-module, since the Eₙ are nonzero and nonpositive. All Γ-projectives represent perfect T-modules by the column calculation, so M has infinite projective dimension.

## 4. The input for the finite-field construction

For a directed dg base make it nonpositive by shifting vertex projectives. A degree-zero arrow can stay in degree zero. Use [two copies and the dual kernel](2026-12-12-152303-a-finite-line-compares-high-ext-and-uses-the-dual-kernel-directly.md#4-two-copies-of-the-base-suffice-to-use-a-returning-kernel-directly) if the adjunction is supplied as a kernel for the left adjoint. In detail, for a base B₀ with left-adjoint kernel K use B = B₀ × B₀. Give J the two entries

    10    Hom_(B₀)(Δ ⊗_(B₀) D B₀, B₀),          01    DK,

where Δ is a finite cell diagonal. The first tensor operation inverts the Serre equivalence D B₀ ⊗ᴸ_(B₀) −. The second after the first gives the right adjoint of K ⊗ᴸ_(B₀) −, by RHom_(B₀)(K,D B₀) ≃ DK and evaluation on perfect objects. Each step preserves the maps in §1 by equivalence or the returning counit. Distinct copies have no maps between their marks. The same argument allows a cyclic list of changes using one such pair of copies per change. One may translate each component of J separately to the bottom, using the maximum of their individual widths for w. This just translates the successive iterates by cumulative shifts. In particular both inequalities of (1) then hold for **every** entry.

Use a projective cell resolution P of the initial signed mark, in its initial component. A finite directed bar resolution works. For the [diagram built from the two ends of each word](2026-12-12-161842-only-the-two-ends-of-a-word-are-needed-at-bounded-height.md#2-the-directed-algebra), use just its two columns (6). On ordinary marks its rank is explicitly

    Σ_v rank B₀(−,0_v) rank M_v + Σₐ rank B₀(−,pₐ) rank M_source(a),

where the M_v here are the raw marked vertex spaces before repetition and shifts. This number is independent of all the later kernels and of the depth of the line. In the [tensor version](2026-12-12-151209-target-length-zero-and-a-tensor-product-suffice-for-arc.md#4-the-tensor-product-and-the-sign) one needs only vanishing from longer to shorter marks. In the [single-square version](2026-12-12-141425-a-signed-orbit-inside-one-square.md) both directions hold.

All parts use fixed integral formulas for free inputs with the indicated comparisons on every field fiber. The column bases give the same integral rank in (2), and either resolution for P is finite free over ℤ and specializes as required. Thus the same ordinary algebra and module work over all fields. In particular the regular-target shift no longer requires any computation of derived Hom. The remaining size of the ordinary algebra depends on the diagrams and their coefficients.
