# The final ARC extension and the cubic path calculation have one q-de Rham model

Date: 2026-12-16T13:19:03+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

There is a direct bridge from the characteristic-zero path fibration to the integral axes. It is visible on the **whole derived endomorphism algebra** of the extension placed at the last source of the ARC construction. Over a commutative ring R put

    Ω_q = R⟨t,c⟩ / (t c − q c t, c²),       |t|=2, |c|=3,      dt=c, dc=0.

Place the differential symbol on the left. This is the coordinate q-de Rham algebra of a line, graded by adding twice the polynomial weight to form degree, counting c as weight one. Indeed

    d(tⁿ)=[n]_q c t^(n−1),            [n]_q=1+q+⋯+q^(n−1).                (1)

The convention on left forms gives the rightward twist in t c. For the coordinate differential see [Scholze, Canonical q-deformations in arithmetic geometry](https://arxiv.org/abs/1606.01796v1), local TeX `references/items/arxiv/1606.01796v1/source/arxiv-source.tex` lines 209–229 and 355–375. We use the explicit polynomial version before any completion, on one fixed coordinate. In particular we can specialize at q=0. No coordinate-independence or commutative enhancement theorem is needed.

* At q=1 the differential is ordinary differentiation. It is also the complete associative model for the untwisted cubic path calculation under the sphere hypotheses below.
* At q=0 it is subtraction of the constant term followed by division by t, with the c attached. This is the case of the **actual axes** xy=0. All its coefficients are 1.

Thus the mechanism for removing the last positive self-extensions works integrally for exactly the reason one can take a first difference from the origin without any factorials. The equivalence concerns the derived self-algebra. The independent vanishing of derived maps to the regular module still matters for ARC.

## 1. The family containing the axes

Use right modules, with multiplication by composition, rightmost map first. Take the [ordinary binary-quadratic family](2026-12-16-112956-a-length-two-divisor-on-the-projective-line-governs-the-last-arc-step.md#2-the-entire-family-exists-over-ℤ) over ℤ[r,s] with

    F=(r y−x)(y−s x),                        q=r s.

The point r=s=0 gives −xy and the point r=s=1 gives (y−x)². Write X,Y for the polynomial endpoints with generators x,y in degree two, and C for the middle term of the extension with class z:X→Y[1]. Over every commutative base change,

    RHom(C,C) ≃ Ω_q                                                        (2)

as unital dg algebras. The same proof applies to any such two endpoints over a field with [Y,X]=0 and the prescribed cyclic mixed module (the brackets denote all graded derived maps). For the original integral construction only the specialized axes are needed.

Here are the chain details. The triangular endomorphisms of the twisted sum for C compute the full answer since the quotient complex is RHom(Y,X), acyclic. The diagonal terms can be replaced by R[x],R[y] by choosing cocycles. Write

    P=R[x,y]/F.

The mixed term may be replaced by P z with the indicated two actions and zero internal differential. For clarity first use R[x,y]z ⊕ R[x,y]h with |z|=1, |h|=4, dh=Fz. It maps to the actual mixed complex by choosing the given representative of z and a primitive, and to P z by projection. Both maps are quasi-isomorphisms by [the universal comparison of the family](2026-12-16-112956-a-length-two-divisor-on-the-projective-line-governs-the-last-arc-step.md#4-specializing-the-complexes). Directly here F is regular over every base as may also be seen by the triangular basis below. Both comparisons preserve the specified cocycle and actions, hence extend to multiplicative comparisons on the triangular endomorphism algebra by using the same off-diagonal extension differential. In particular the conclusion about multiplication is stronger than an additive fibre computation.

In the resulting complex the diagonal is R[x]⊕R[y], the square-zero off-diagonal is P z, with y acting from the left and x from the right. Use the sign in which

    d(f,g)=(f(x)−g(y))z.

Send 1 to (1,1), t to (x,r y), c to (x−r y)z. The relation (y−s x)(x−r y)=0 gives t c=q c t. In positive polynomial weight n, the two mixed basis elements can be taken to be

    w₀=x^(n−1)(x−r y),                    yⁿ.

Indeed in the free degree-n polynomials take w_i=x^(n−1−i)yⁱ(x−r y), 0≤i<n, together with yⁿ. This is a unit triangular basis. The multiples of F give just the successive differences w_{i+1}−s w_i, up to sign. In particular they are independent and the indicated quotient basis works even when both r and s vanish. The element c t^(n−1) maps to w₀ z, and tⁿ to (xⁿ,rⁿ yⁿ). Modulo these two elements the remaining column of the differential is (0,yⁿ)↦−yⁿ z, an identity up to sign. Weight zero has just the same cancellation after retaining the unit. This proves (2).

In particular over any R all positive self-cohomology vanishes precisely if every [n]_q is a unit. In one direction use the explicit two-term complexes. In the other, vanishing of each cokernel implies the corresponding unit condition. The relation to the source and its symmetric trivial extension is [the regular obstruction and tensor algebra formula](2026-12-16-113525-integers-quantum-integers-and-units-as-regular-ext-differentials.md#1-two-slopes-or-one-double-slope). Equivalently they use the positive-weight ideal of Ω_q with a shift of one or its free tensor algebra after a shift of two. These descriptions use respectively the complex and the free algebra on that complex, with the differential retained.

## 2. A recognition lemma for a path calculation

Here is the reason that the same algebra occurs on the other side of the bridge. We include every sphere degree h+1≥2. Let P be a unital dg algebra with an exhaustive increasing multiplicative filtration Fᵢ starting at F₀ and F₋₁=0. Suppose its associated graded cohomology, with filtration index as a second grading, is

    R⟨u,c⟩/(u c−λ c u, c²),       |u|=h, |c|=h+1,       index(u)=1, index(c)=0,

freely spanned by uⁱ,c uⁱ. Suppose the first connecting differential sends u to c, with that normalization. Then **P is quasi-isomorphic as an associative dg algebra** to the displayed algebra with differential du=c. No further operation on surviving classes needs to be chosen. In particular when h=2 it is Ω_λ.

To prove this we construct a common free resolution. Denote the displayed algebra with differential by A. In its normalized bar use suspension lowering degrees by one. Inside the tensor coalgebra take the coaugmentation and the elements, n≥1,

    Sₙ=[c]ⁿ,        Rₙ=Σ_{i=0}^{n−1} λⁱ [c]ⁱ[u][c]^(n−1−i).

They span a dg subcoalgebra. Deconcatenation respects this span by cutting before or after u. The bar product differential vanishes since adjacent u,c and c,u terms have opposite suspension signs, and c²=0. The internal differential sends Rₙ to ±[n]_Q Sₙ with Q=(−1)^h λ, and vanishes on Sₙ. Form its cobar J, the free dg algebra on letters sₙ,rₙ of degrees nh+1,nh respectively. The differential is the cut differential and this internal term. Filter by the number of r letters. The canonical bar twisting map gives J→A sending s₁,r₁ to c,u and all longer letters to zero, with consistent choices of the suspension signs.

This comparison is a quasi-isomorphism on associated graded complexes. For detail, there the internal term disappears. Fix the total expanded length and order the expanded words lexicographically with u>c, expanding each Rₙ at its leading term. The associated leading calculation has the two forbidden pairs cc,uc. Indeed the leading blocks are cⁿ or u c^(n−1). The cut terms preserving the leading word are exactly all ways to split such a block. Every other term lowers the word, and rewriting uc as λ cu lowers it on the target too. For any fixed expanded word the cuts at all other pairs are mandatory, and the differential inserts a cut at one of the forbidden pairs still uncut. This is a tensor product of identity disks when such a pair exists, and gives one surviving copy for the words uⁱ,c uⁱ. One can equally cancel by the first optional cut, since the cut signs anticommute. All these filtrations at fixed expanded length are finite. This proves the associated graded assertion, including at λ=0.

Construct J→P as follows. Send s₁ to a representative of c in F₀, and r₁ to a lift of u with differential that representative. Such choices exist by the stated connecting map, adjusting in F₀ or defining the representative of c by the differential. Send each further sₙ into F₀ and rₙ into F₁, in increasing n with sₙ before rₙ. Each prescribed differential is already a cycle, by the cobar identity. For sₙ its degree nh+2 is above the cohomology of F₀. For rₙ, n≥3, degree nh+1 is above the cohomology of F₁, whose maximum is 2h+1 by the two filtration pieces. For r₂ the obstruction maps in F₁/F₀ to the commutation relation on u,c, hence is zero there. The internal s₂ term lies in F₀. Since F₀ has no cohomology in degree 2h+1 either, the obstruction vanishes. Thus the map exists. On associated graded cohomology it carries the two algebra generators to the prescribed ones, hence is an isomorphism by the computation for J. Induct on the finite filtration stages and take the exact directed union. This proves the lemma without a convergence assumption on an infinite completed filtration.

Apply the lemma to the ordinary cochains with the cut model C(K[h],b) in [the twisted sphere calculation](2026-12-14-050315-the-product-of-the-two-surviving-classes-on-a-twisted-sphere.md#the-product-that-retains-the-largest-number-of-marks). In detail, take a finite-dimensional algebra T over a field, a bimodule K projective on both sides, a right sphere module X with self-Ext k in degrees 0,h+1 only, and an isomorphism ψ:X⊗_T K→X taking the evaluation of b to a generator c. Let λ be the scalar on c of f↦ψ(f⊗1)ψ⁻¹. The filtration by number of marks has exactly the graded product above and the first differential du=c, by the cut calculation and [the connecting map](2026-12-14-050315-the-product-of-the-two-surviving-classes-on-a-twisted-sphere.md#connecting-maps-and-why-no-later-attachment-is-hidden). This gives the complete dg answer. For h=2 and K=T with the ordinary return, λ=1. Thus the [ordinary characteristic-zero cubic path construction](2026-12-13-230032-inserting-a-relation-in-an-ordinary-resolution-gives-the-path-fibration.md) and the double point r=s=1 have the same endomorphism model, which also explains their common failure after specialization to characteristic p under the sphere hypotheses.

In §1 the source shift parameter q need not come from such a bimodule return. The two polynomial endpoints implement the differential by their *difference on an extension*. This is how the integral degeneration q=0 can occur independently of constraints on a self-return of a single sphere.

## 3. The first failure is a Cartier calculation

For h=2 over a field suppose m is the first positive index with [m]_q=0. Then qᵐ=1 and the vanishing indices are exactly the positive multiples of m. In Ω_q the elements

    tᵐ,              c t^(m−1)

are closed, commute and the second squares to zero. They give a quasi-isomorphism from the polynomial algebra times the exterior algebra on these two classes, with zero differential, by (1). At q=1 in characteristic p this is the inverse Cartier formula for the affine line with the weights regraded. In general it supplies formality, including of the twisted ordinary example with the corresponding parameter. For arbitrary h the same proof uses the first zero of [m]_Q, takes the surviving monomials uᵐ,c u^(m−1) and uses the commutation scalar λᵐ for these monomials.

There is also a relation between successive failures before passing to a field. In the algebra Ω_q over any commutative ring the substitution

    Ω_{qᵐ} → Ω_q,           T ↦ tᵐ,          C ↦ [m]_q c t^(m−1)            (3)

is a dg map when the source degrees are 2m,2m+1. It uses [mn]_q=[m]_q [n]_{qᵐ}. Suppose [m]_q is a nonzerodivisor and modulo it [j]_q is invertible for 1≤j<m. Then only the multiples of m survive there, by the period m and the unit tests. Identify the answer by the same two monomials as above. The Bockstein of [m]_q is **ordinary differentiation** in these new variables. Indeed lift t^(mn), apply d, divide by [m]_q and reduce. The result is n c t^(mn−1), since qᵐ=1 after reduction. The other differential is zero. This applies at q=1 over ℤ with m=p. The analogous calculation at q a primitive m-th root after starting with the local ring of ℚ[q] at its cyclotomic prime uses the same division.

For example at q=1 the successive integral p-Bockstein pages starting with mod-p cohomology have the same form in degrees 2pʳ,2pʳ+1 at page r≥1. The differential is differentiation in t^(pʳ) with differential symbol c t^(pʳ−1). To check this directly, each polynomial weight n≥1 is an independent two-term complex with coefficient n. It survives to page r exactly when pʳ divides n and then has differential n/pʳ modulo p. Thus the path-space obstruction repeats at all powers of p. At the original axes there are no positive-weight terms on even the first cohomology page.
