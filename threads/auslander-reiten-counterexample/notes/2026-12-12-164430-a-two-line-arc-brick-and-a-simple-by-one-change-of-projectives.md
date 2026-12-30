# A two-dimensional ordinary witness and one change of projectives for a simple

Date: 2026-12-12T16:44:30+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The uniform finite-field construction can end with **two one-dimensional spaces and one identity arrow**. Over this ordinary algebra they are a nonprojective ARC brick. Replacing just one projective by a two-term complex gives a one-dimensional simple ARC witness over a second ordinary algebra. Both algebras can be taken over ℤ, with the same modules in every characteristic. The dimensions of the algebras remain an issue.

The reason for the small module is that the initial signed mark can be made a projective supported at a single new vertex. We only need to preserve derived maps *from* the orbit. All the required maps in the other direction into that new vertex already vanish. There is no need for a smooth algebra at this step.

## 1. A strict generator of the negative self-map

Use the [tensor product and four terms](2026-12-12-151209-target-length-zero-and-a-tensor-product-suffice-for-arc.md#4-the-tensor-product-and-the-sign) before the finite window. For an explicit adjoint use the [bounded-height construction](2026-12-12-161842-only-the-two-ends-of-a-word-are-needed-at-bounded-height.md). Write B for its starting directed dg algebra, P for the two-column resolution of the initial mark, and Eᵢ for the successive marks on this component, with E₀ represented by P. Thus

    RHom_B(Eᵢ,P) = 0   for i > 0,            H* End_B(P) = k in degrees 0,−1.

These statements hold over every field. Here and below equalities to zero for complexes mean acyclicity.

There is a closed endomorphism u of P of degree −1, with u² = 0 **on the complex**, representing that negative class. Indeed take the final root line U⟨−2⟩ in (5) of the tensor construction. Its inclusion survives on the diagonal. Of the other three terms the middle two cancel and the first is in degree 1. The derivative of s cancels the latter, leaving the final root contribution in degree −1 of the symbol cochains. The letter c representing that final root line has degree 2. No letter differential uses c, since the final line is a subcomplex with no outgoing matrix entries. This also holds after adding the s term at the other end.

In the [two columns, formula (6)](2026-12-12-161842-only-the-two-ends-of-a-word-are-needed-at-bounded-height.md#2-the-directed-algebra) take u zero on all generators except the c symbol with its marked root input. Send that generator to the root vertex generator multiplied by the empty path from the starting layer to p_c. This is the closed link in B(p_c,0). Extend with the sign for a graded left module map. The c symbol has degree 1 including its resolution shift. Nothing in the differential lands in that symbol, and the image generator is closed. Thus u is closed and its square vanishes. Composing with the augmentation gives exactly the surviving variation of c. In particular this construction is integral. One can use the final root line of the [single punctured square](2026-12-12-141425-a-signed-orbit-inside-one-square.md#1-a-cochain-complex-between-the-two-slices) in the same manner.

Shift the vertices to put B in nonpositive degrees. This transports the closed endomorphism and its square. Put

    L = k ⊕ k ε,              |ε| = −1,           ε² = 0,           ∂ε = 0.

The rule p ε = (−1)^|p| u(p) makes P a B–L bimodule and induces a quasi-isomorphism from the graded opposite of L to End_B(P). Use the same rule over ℤ with the fiberwise assertion. A translation of P is allowed throughout.

## 2. A projective at one new vertex

Let Pᵛ = Hom_B(P,B), with the L–B actions from P. Translate P sufficiently far to the right to make Pᵛ nonpositive. Take

    C = ( B    0 )
        ( Pᵛ   L )

with idempotents f,e respectively. Use P with this translation, and allow separate translations of the marks, which do not affect any vanishing in all degrees. The new projective C e is supported at e and is L there.

There are two tensor functors on perfect modules

    I : B → C    given by C f,                R : C → B    given by (B,P).

In R the right action through Pᵛ uses evaluation P ⊗_L Pᵛ → B. This is the usual graded evaluation, sending p ⊗ h to (−1)^(|p||h|) h(p). The actions agree by construction. Thus R I is identity, I is fully faithful and R(C e) = P.

For any perfect B-object Y, applying R gives isomorphisms on all graded maps

    C e → C e,                C e → IY.

The first follows from §1. For the second, the source complex is e C f ⊗ᴸ_B Y = Pᵛ ⊗ᴸ_B Y and evaluation identifies it with RHom_B(P,Y). Maps IY → C e always vanish by f C e = 0. In particular, for i > 0, R also gives isomorphisms on all graded maps from I Eᵢ to C e, since the target groups are zero by the orbit vanishing. On maps between induced objects this is automatic.

Use the cyclic list of tensor operations in the [direct module construction](2026-12-12-163836-placing-the-square-zero-ideal-below-the-starting-resolution-gives-the-module-directly.md#4-the-input-for-the-finite-field-construction), replacing the start of a period by

    C  ──R──►  B  ──the previous period──►  B  ──I──►  C.

Use distinct copies of the two displayed B's. At C start with C e. The following visits to C give I Eᵢ up to translation. All operations preserve the graded maps from the current mark to every perfect target by the preceding calculation and the original adjunctions. For R it suffices to test C e and the I-images of the old projectives, which generate. Also every positive iterate has zero maps back to C e. At a different component this is automatic, and at C use f C e = 0. The self-maps of C e are nonpositive.

This verifies the exact hypotheses of the [degree-gap argument](2026-12-12-163836-placing-the-square-zero-ideal-below-the-starting-resolution-gives-the-module-directly.md) for the product of these bases and the sum of the connecting bimodules as square-zero ideal J. In particular the new corner L requires no diagonal resolution. The two new coefficients have total ranks dim B + dim P and dim B + dim Pᵛ. No composite kernel is formed.

## 3. Two lines

Let w bound the widths of the individual coefficients, where width is the greatest occupied degree minus the least. Choose the line −d,…,0 large enough for the bases, with d ≥ 2w+4. Translate each coefficient to have lowest degree −d. Place the unit of C e in layer

    t = −w−1,                and let b = t−1.

Then b ≥ −d+2 and b ≥ −d+w. These are the two gap inequalities with extra room below b. Use the ordinary algebra Γ of the line as defined in the linked argument. Its module M supported at (e,t) and (e,b) has k at each and

    ε : (e,t) → (e,b)     the identity.

The differential arrows act by zero. So do all remaining nonidentity base arrows and all ideal entries. This is exactly the translated projective C e inflated to the square-zero algebra. By the degree-gap proof it has infinite projective dimension and Extⁱ_Γ(M,M ⊕ Γ) = 0 for i > 0. Its ordinary endomorphism ring is k since the two lines are joined by the identity.

## 4. One change for a one-dimensional simple

Abbreviate the two idempotents by t,b. Write Pₓ = Γ x for the column at any vertex x and δ for the differential arrow. In the b column only the e corner of C can contribute, since f C e is zero and all ideal entries send the column below the line. The basis of this column is

    1_b,                 δ,                 ε,                δε

at vertices b,t,b−1,b respectively, where b−1 denotes the e vertex one layer below b. This follows from the column basis of the line, and it also holds at b−1 since b ≥ −d+2. The t column has the same form with layers translated by one, so b Γ t has rank one, spanned by ε.

Take Q to be a sum of the Pₓ, x ≠ b, one for each basis element of b Γ x. Map

    a : P_b → Q

by right multiplication by those elements. Include ε for the t component and δ for the b−1 component. These individual bases are given by the same column formula. Then

* every map P_b → Pₓ for x ≠ b factors through a,
* Hom(Pₓ,a) is injective for x ≠ b.

For the second assertion there are only two nonzero spaces to check. The element δ at t is detected by multiplying on the right by ε, since δε in the t column is nonzero. The element ε at b−1 is detected by δ, since εδ = −δε in the b−1 column is nonzero. This includes characteristic two.

Put U = cone(a), with P_b in degree −1 and Q in degree zero, and set

    G = U ⊕ ⨁_(x≠b) Pₓ,                   A = End_(Kᵇ(proj Γ))(G)ᵒᵖ.

This is a tilting complex. The retained columns and U generate by the triangle of a. The only possible nonzero shifted maps are in degrees ±1. From U to a retained column in degree 1 use the first assertion, and the same assertion for maps to Q kills degree 1 from U to itself. From a retained column to U in degree −1 use the second assertion. A degree −1 self-map of U requires a map Q → P_b killed by a, zero by the second assertion again. The remaining vanishings follow from the two degrees occupied.

The derived equivalence given by RHom_Γ(G,−) now sends M to the line at the retained t summand. Indeed Hom(Q,M) → Hom(P_b,M) is the identity between two lines, since there is one t summand and ε acts by identity. Thus U contributes nothing and only P_t survives. Moreover RHom_Γ(M,G) is nonpositive by the previous vanishing and the triangle of a. This proves the regular-target vanishing over A. The self-maps and nonperfection are preserved under the equivalence. Consequently the line is a simple ARC witness. One can see the equivalence directly by using the dg endomorphism ring of G. Tensor and Hom are inverse on the compact generators and hence on their localizing closures, and truncating the endomorphism ring at degree zero identifies it up to quasi-isomorphism with its ordinary cohomology algebra.

## 5. Integral size and specialization

Use the constructions over ℤ. Vertex groups and coefficient groups are finite free. All bases in a can be taken integrally, and the two injectivity tests use units. The endomorphism complex of G is bounded finite free over ℤ. It has cohomology only in degree zero on every field fiber, so the integral cohomology is free, concentrated in degree zero and commutes with base change. Indeed rational coefficients detect the free part, and a torsion summand would appear in two adjacent degrees modulo a prime dividing it, by the universal coefficient sequence. The line is Hom(G,M) in degree-zero cohomology, with its action by precomposition, and the same calculation or the identity map between the two lines gives specialization.

This construction preserves the [polynomial size estimate after factorization](2026-12-12-161842-only-the-two-ends-of-a-word-are-needed-at-bounded-height.md#5-size-and-ordinary-realization). The new coefficients and corner use only a projective cell representative and its dual, both of polynomial rank by the two columns. Vertex shifts and the further translation of P require only bounded degrees at bounded levels. For example if r is the rank of Γ, Q uses at most r columns and the sum of the retained columns has rank at most r. The endomorphism ring above has rank at most (r²+2r)² by counting linear maps of the underlying groups. Thus even the change to a one-dimensional simple needs no repeated shortening. For a refutation alone one may stop at the two lines.
