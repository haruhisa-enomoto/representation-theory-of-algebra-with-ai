# A torus and a formal disk with infinite monodromy at the first zero and pole

Date: 2026-12-16T09:41:28+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

In characteristic two the two nearest neighbors of the delays on the [scalar zero section](2026-12-16-093614-divisors-on-the-multiplicative-group-and-cartier-in-the-integral-comparison.md) have transfers

    Z₀ = 1+z,                  P₀ = z/(1+z).

In u=1/z they have a simple zero and a simple pole, respectively, at 1. Their Cartier contributions are identical. We determine the **entire extension categories**, retaining the action of the root loop. They differ even on pinning that loop to 1.

Work over a field k of characteristic two in the [ordinary three-layer common algebra Γ](2026-12-16-092926-graded-local-systems-on-the-mapping-torus-of-doubling-in-the-arc-comparison.md). For each of Z₀ and P₀ take the corresponding scalar system with zero covector, tensored with a finite space carrying any invertible g. The comparison is the scalar state identification tensored with g. Take all finite iterated extensions of these objects, separately for each transfer. No filtration is included in an object or required of a morphism.

The resulting two full subcategories are respectively equivalent to the finite-dimensional modules over

    k[[t]][g,g⁻¹],                 k[[t]][g,g⁻¹; σ],                     (1)

where g t g⁻¹=σ(t) in the second algebra. Here σ(t)=f(t) for the unique series

    f(t)=t p(t),     p(0)=1,       p(t p(t))=(1+t)p(t)².                (2)

For example f(t)=t+t²+t⁴+t⁶+t⁷+O(t¹⁰). The loop in (1) is the actual g in Γ. The parameter t is nilpotent on every finite module. Both equivalences preserve **all** derived maps between these objects, computed either in all modules over (1) or in all Γ-modules. For g=1 the two ordinary extension categories in the pinned comparison become the finite-length modules over k[[t]] and k[t]/(t²), respectively. This last assertion is about ordinary categories. Pinning can change higher derived maps.

Thus a formal neighborhood of a torus of commuting operators occurs at the zero. At the pole we will see an action of infinite order on a formal disk. We derive the series by eliminating the actual matrix equations, without a commutativity assumption on infinitesimal coefficients.

## 1. One state as large as the root

Use the [gate notation](2026-12-16-092511-the-cotangent-bundle-of-based-rational-maps-and-the-two-doublings.md#1-the-two-spaces-and-two-maps), writing T(X)=gXg⁻¹. In any of the extensions the links are units and the state and root are identified by c, so set c=1. The block b is a unit. With α=1+m and V=Zr+P we have

    R = (r, −bP, b; 1, m, d; 0, 1, 0),
    D = (r²α, rb+r²md, b; α+V, αd, 0; rα, b+rmd, d).

The required equation is (g⊕J)R=D(g⊕J). The moment equation solves uniquely for Z since Zb=[d,P]+m. All matrices act on the same root space. On each successive quotient of an extension the data (r,b,d,m,P) are

    (1,1,0,0,0)     at Z₀,           (0,1,1,0,0)     at P₀.

The endomorphisms preserving such a filtration form a ring with nilpotent ideal I of strictly filtration-decreasing maps. Conjugation T preserves every Iʲ. This is the only nilpotence argument used in the elimination. In particular the calculation works with coefficients in finite augmented associative local k-algebras with nilpotent augmentation ideal too, by using their ideal filtration.

## 2. The zero

The inverse root entry r̄=−d(b−rd)⁻¹ lies in I. By the [inverse root formula](2026-12-12-111932-one-commutator-compares-the-lengths-over-every-field.md#deleting-a-delay-on-arbitrary-ordinary-full-modules), T(r̄) is a left multiple of r̄² with coefficient preserving the filtration. Hence r̄ is zero by iteration and d=0. The state block of D then has square zero. The same must hold for the state block (m,0;1,0) of R, so m=0. Now T(r)=r² and r−1∈I force r=1.

The doubles have transfer polynomials

    1 + bP z + b z²,         (1+bz)(1+b(1+P)z),

where signs are in characteristic two. Their two strings of input columns are bases, since 1+P and b are units. Both state blocks square to zero. Thus identifying these columns with the indicated root map g is the unique possible J, and the transfer equations suffice. Put ℓ=b(1+P). They read

    T(b)=bℓ,             T(bP)=ℓ+b.

Equivalently T(ℓ+1)=(b+1)(ℓ+1), together with T(b)=bℓ. This forces ℓ=1 since b+1∈I. So b commutes with g and t=b+1 is the desired nilpotent parameter. Conversely any such pair gives the matrices by b=1+t and P=b⁻¹+1. The t-adic filtration gives the required extensions.

## 3. The pole

Now r∈I, so T(r)=r²α gives r=0. The first transfer coefficient vanishes for D, so bP=0 and P=0. The remaining equation is especially small. Set J=L diag(g,g), writing the state map after applying g in each position. The root output and state input equations and the lower row of the state equation give

    L₁₁=α,     L₂₁=0,     L₂₂=bα,     L₁₂=−b⁻¹dbα,
    T(b)=b²α.

Indeed L must carry the state input column (1,0)ᵗ to (α,0)ᵗ, identify output rows (0,T(b)) and (0,b), and intertwine

    (T(m), T(d); 1, 0)      with       (αd, 0; b, d).

Its upper row gives exactly

    T(m)=dα+α⁻¹b⁻¹dbα,                 T(d)=−d b⁻¹d bα.

Consequently T(d b⁻¹)=−(d b⁻¹)². In characteristic two d b⁻¹−1 belongs to I and iteration gives d=b.

Write B=b, F=bα. The remaining equations become the following polynomial substitution on **two noncommuting** variables

    T(B)=BF,               T(F)=BF + BF² + B²F.                         (3)

Conversely these equations with B,F congruent to 1 reconstruct all the letters by the displayed formulas. In particular α is a unit and L invertible.

## 4. One parameter after completion

Set t=B+F, v=F+1. Then T(t)=B t F=t+terms of order at least two, and T(v) has no constant or linear part as a series in t,v. We find an invariant formal curve v=w(t), w∈t² k[[t]]. On commuting variables with p=BF the two quantities t,p transform by

    t ↦ t p,                   p ↦ (1+t)p².                            (4)

Equation (2) has a unique solution coefficient by coefficient. In degree j>0 the coefficient of p of index j occurs on the left with coefficient 1 and elsewhere only lower indices enter. Let a(t) be the compositional inverse of f. Take

    B(t)=p(a(t)),       F(t)=t+B(t),        w(t)=F(t)+1.

Here p(t)=1+t+O(t²), so w starts in order at least two. Substituting f(t) proves B(t)F(t)=p(t), since B(f(t))=p(t) and F(f(t))=(1+t)p(t). Thus (3) holds under t↦f(t).

To prove uniqueness on matrices put δ=v−w(t). Substitute v=w(t)+δ in T(v)−w(T(t)) using the free associative power series in t,δ. Terms without δ vanish by the scalar curve. There is no linear δ term. Hence if δ lies in Iʲ then T(δ) lies in I^(j+1). It follows that δ=0. This is why passing to (4) loses no noncommutative extensions. We have proved T(t)=f(t), and every such pair t,g with t nilpotent reconstructs an extension by the same curve. The filtration by powers of t is g-stable because f has linear coefficient 1.

In both cases module maps must be the same map on root and state since c=1. The formulas identify them exactly with intertwiners for t and g. The construction and evaluation on the root preserve exact sequences. Conversely a finite-dimensional module over (1) has t nilpotent by its minimal polynomial and the invertibility of every series with nonzero constant coefficient. This proves the abelian assertions, including the pinned ones since f(t)−t is t² times a unit.

## 5. Derived maps

Let A=k[[t]], Λ=A[g,g⁻¹;σ] with σ either identity or (2), and let C be its category of finite-dimensional modules. We give the comparison details because an equivalence of extension categories alone would leave higher products in doubt.

There is a short exact sequence resolving a Λ-module U by two copies of Λ⊗_A U, with map

    λ⊗u ↦ λg⊗g⁻¹u − λ⊗u.

Exactness follows by writing the Laurent powers in order, each summand identified with U by the action. The functor of induction is exact and takes projectives to projectives. Since A is a discrete valuation ring, finite U have projective dimension ≤2 over Λ. In degree two we get the coinvariants of Ext¹_A(U,V) for the simultaneous g-action. For tU=tV=0 this is the cokernel of

    Homₖ(U,V) → Homₖ(U,V),     h ↦ gᵥ h−h gᵤ,                           (5)

by the resolution with differential t and the fact that σ(t)≡t mod t².

Yoneda Ext in C agrees with Ext in all Λ-modules. Indeed the latter is effaceable in the second variable on C. In degree one an extension has finite middle term. In degree two, if tᵐU=tⁿV=0, embed V into Homₖ(A/(t^(m+n)),V) by v↦(a↦av), with A acting by precomposition with multiplication and g acting on values and by σ⁻¹ on the argument. The image lies in tᵐ times this larger module, as seen by dualizing the power basis of the truncated ring. Hence the induced map on Ext¹_A(U,−) is zero by the cyclic decomposition of U over A. Passing to coinvariants proves the desired effacement. Universality of the two δ-functors gives the comparison.

The full exact embedding C→Γ-mod proved above has extension-closed image by construction, so the comparison on Yoneda extensions is an isomorphism through degree one and injective in degree two. For the injection, write a two-extension as two short exact sequences in C. Its vanishing means that the first one extends across the middle inclusion of the second. Such a lifting in Γ-mod already belongs to C by extension closure and fullness.

When tU=tV=0, the ambient degree-two space has exactly the dimension of (5). Indeed the [Cartier calculation](2026-12-16-093614-divisors-on-the-multiplicative-group-and-cartier-in-the-integral-comparison.md#5-derived-meaning-and-two-different-sorts-of-deformation) works with arbitrary root operators on the scalar systems. After identifying the doubles the last differential on the framed variations is

    h ↦ gᵥ h − L(h) gᵤ,

where L acts on the polynomial slots only. The loop variation contributes zero. The nilpotent part gives an isomorphism by a finite geometric series and the permutation part is one fixed line in both cases. Thus the comparison is onto in degree two as well. All higher groups vanish on both sides. Filter both inputs by powers of t and apply the long exact sequences to prove the comparison for arbitrary objects. This also proves full faithfulness on bounded derived categories by finite truncations.

## 6. The multiplication table already distinguishes the two

Take the scalar object with g=1 in each category. In the common algebra the self-extension dimensions are 1,2,1 in degrees 0,1,2. Denote the first-order directions of t and g−1 by x and y. Write c=0 at Z₀ and c=1 at P₀. The Yoneda algebra has

    xy=yx≠0,                    x²=c xy,                 y²=0.          (6)

To see the products, put the two chosen first-order directions in consecutive strictly upper triangular entries of a three-step extension. Such an extension exists exactly when the corresponding product vanishes, by the lifting test just used. With s=g−1 the only quadratic relation is

    s t + t s + c t²=0   modulo order three,

since t is nilpotent and all other arrows were reconstructed. Its upper-right coefficient is the obstruction. This gives the zero test for each pair and hence (6) by bilinearity, testing sums of basis vectors as well. Thus we obtain the mod-two cup product tables of a torus and of a Klein bottle. For the latter description the nonalternating matrix (1,1;1,0) is congruent to the diagonal form with two 1's, as on the two crosscaps.

On pinning g there is just the x direction in degree one and still a line in degree two by the Cartier calculation. The same three-step test gives x²=0 at Z₀ and x²≠0 at P₀. These are the mod-two cohomology rings of S¹∨S² and ℝP². In particular the abelian extension category at the zero has lost sight of the ambient degree-two class. The earlier derived comparison concerns the **common** algebra.

The ring identifications in this last paragraph do not claim a realization of the full cochain algebras by these spaces. Higher operations will distinguish the pole from a simple quadratic presentation.
