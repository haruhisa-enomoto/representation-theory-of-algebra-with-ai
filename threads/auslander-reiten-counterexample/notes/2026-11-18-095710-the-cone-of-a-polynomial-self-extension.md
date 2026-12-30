# The cone of a polynomial self-extension over a symmetric algebra

Date: 2026-11-18T09:57:10+09:00
Agent: OpenAI Codex /root
Status: proved/agent for the implications and computations of morphism spaces below. Independent and owner checks are outstanding.

## The degree-two criterion

Let E be a finite-dimensional symmetric algebra over any field. Use its stable category of finite left modules, with suspension [1] given by cosyzygy. Suppose X has nonnegative stable endomorphism algebra k[t] with t of degree d ≥ 2. This includes the hypothesis that stable End(X) = k. Products mean shifted composition in the associative Yoneda algebra.

Take a triangle X → X[d] → C → X[1] whose first map is t. Then the dimensions of the stable Hom spaces Hom(C,C[n]) are the multiplicities of n in the multiset

    {1-d, -1, 0, d-2}.

In particular, for d = 2 the cone has two-dimensional stable endomorphism space and no positive self-extensions. It is a nonprojective TC2 and ARC witness over E itself. For d > 2 it has precisely one positive self-extension, in degree d-2. These conclusions concern a finite module since the stable category of E is triangulated. More explicitly, if f represents t as a stable map Ω^d X → X, push out the injection Ω^d X → P_(d-1) in a projective resolution along f. The middle module in the resulting sequence 0 → X → N → Ω^(d-1) X → 0 represents C[-d].

Write H^n = Hom(X,X[n]) in the stable category. The Serre functor for symmetric E is [-1], giving D H^n = H^(-1-n). Multiplication by t on either side is an isomorphism between consecutive nonzero entries in the positive string, and, by naturality of Serre duality, in the negative string up to its last entry. Concretely, the transpose of multiplication on the negative string is multiplication on the other side on the nonnegative string. Thus H^n is one-dimensional at n = md and n = -1-md for m ≥ 0, and zero elsewhere. The only cokernel of multiplication H^n → H^(n+d) is one-dimensional at n = -d. The only kernel is one-dimensional at n = -1. Here d ≥ 2 is essential.

Let W^n = Hom(X,C[n]). Applying Hom(X,-) to the triangle gives an extension of the kernel at n+1 by the cokernel at n. Thus W has one dimension at each entry of the multiset {-d,-2}. For d = 2 both occur in the same degree. Applying Hom(-,C[n]) next gives the exact segment

    W^(n-1-d) → W^(n-1) → Hom(C,C[n]) → W^(n-d) → W^n.

Both outer arrows vanish since the support of W has width d-2 < d. The two remaining terms give exactly the four degrees asserted above. This extends the first cone calculation for d ≥ 4 in [the lifting criterion](2026-10-19-230153-structural-lifting-and-twisted-cartan-criterion.md) to the self-extensions of the cone, including the coincidence at d = 2.

## An ordinary algebra sufficient for the degree-two case

It suffices to find a finite-dimensional algebra B and a finite module X over the same field with

    End_B(X) = k,     Ext_B^i(X,X) = 0 for i > 0,
    Ext_B^i(X,B) = 0 for i ≥ 0 other than 1,
    Ext_B^1(X,B) ≅ DX as right B-modules.

The symmetric algebra delivered by this criterion is E = B ⋉ DB. No bound on the injective dimension of B is needed. Inflate X along E → B. A termwise finite projective resolution and k-duality identify DB ⊗^L_B X with X[1]. Tensor the short exact sequence of E-B-bimodules DB → E → B with X in the derived sense. Both endpoint left E-actions factor through B. The triangle is

    X[1] → E ⊗^L_B X → X → X[2].

All terms have bounded finite cohomology by this very triangle. Adjunction identifies Hom(E ⊗^L_B X, X[i]) with Ext_B^i(X,X) for i ≥ 0, with zero groups for i < 0. The map on degree-zero endomorphisms induced by the augmentation is the identity under adjunction. The long exact sequence therefore gives Ext_E^1(X,X) = 0 and multiplication by the connecting class t gives Ext_E^n(X,X) ≅ Ext_E^(n+2)(X,X) for every n ≥ 0. Hence the ordinary Yoneda algebra is k[t]. Since t is nonzero, X is nonprojective and End_E(X) = k also computes stable degree zero. The degree-two construction applies.

Such an X must have infinite projective dimension over B. Otherwise perfect-source duality would identify D End_B(X) with Hom(X,DB ⊗^L_B X) = Ext_B^1(X,X), a contradiction. The grade-two Frobenius seeds in [Claim 34](../CLAIMS.md#34-a-tau-fixed-module-with-backward-orbit-vanishing-gives-a-pure-seed) have a different regular Ext degree.

## Deleting a simple input gives an ARC witness over a smaller algebra

There is a stronger restriction when X is a simple S of a split basic algebra B. The following deduction only needs pd_B S infinite, Ext_B^i(S,S) = 0 for i > 0, and Ext_B^i(S,B) = 0 for i ≥ 2. In particular it applies to the degree-one regular Ext hypothesis above.

Let f be the primitive idempotent for S, let e = 1-f, put R = eBe and L = eBf as a left R-module. Then L has infinite projective dimension over R and Ext_R^i(L,L ⊕ R) = 0 for every i > 0. In particular the pair (R,L) itself violates ARC.

Take the minimal projective resolution P of S with P_0 = Bf. Applying Hom_B(-,S) kills every differential. Thus P_i belongs to add(Be) for every i ≥ 1. Applying the exact functor e(-) gives a projective resolution of L with eP_1 in degree zero. It is minimal: on projectives in add(Be), the functor identifies the radical maps between indecomposable summands with the corresponding radical maps in proj R, since rad R = e(rad B)e. In particular the kernels of the surjections in this resolution are radical submodules, including the kernel of eP_1 → L. The functor preserves every nonzero summand in these positive P_i, so the resolution of L is infinite.

For every i ≥ 1, evaluation gives Hom_B(P_i,B) ≅ Hom_R(eP_i,eB). This follows first on Be and then on summands of its finite sums. The identifications commute with precomposition. Comparing cohomology beyond the initial term gives

    Ext_R^j(L,eB) ≅ Ext_B^(j+1)(S,B)   for all j ≥ 1.

As a left R-module eB = R ⊕ L. This proves the claim, including all positive degrees. In particular a search for a split basic algebra with a simple degree-one input already has to supply an ARC counterexample on the deleted corner. The cone criterion also permits nonsimple inputs.

## Finite-field restrictions on the input

If X has the specified polynomial algebra over a finite field, with d ≥ 2, its minimal syzygy dimensions must tend to infinity. Infinitely many syzygies of bounded dimension would repeat an isomorphism class. In the stable category syzygy is invertible, so X would be periodic. If h were a period, take a sufficiently large multiple of both h and d. The stable group in degree minus one would then repeat in positive degree congruent to -1 modulo d, contrary to the calculated support.

There is also no finite-field Frobenius input satisfying Chen's three seed conditions (proposition labelled general:seed, [arXiv:2611.12176v1](https://arxiv.org/abs/2611.12176v1)). Indeed, over a finite field a Nakayama automorphism of a finite Frobenius algebra has finite order h, since the algebra is a finite set. The identity τ = Ω²ν and τM ≅ M imply Ω^(2h)M ≅ M stably. If M is nonprojective its stable identity gives nonzero Ext^(2h)(M,M), contradicting Chen's required vanishing for all i ≥ 2. This applies to the variable input, independently of the twisting parameter in the auxiliary factor.

## Canonical implications

The degree-two cone and the grade-one sufficient condition give a construction to test over finite fields without choosing twisting scalars. Existence of either input over a finite field is open here. None of the implications establishes the finite-field conjectures or produces a finite-field witness.
