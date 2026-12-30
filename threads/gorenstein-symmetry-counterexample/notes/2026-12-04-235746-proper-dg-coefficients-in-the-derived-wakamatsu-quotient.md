# Perfect complexes as coefficients of the Wakamatsu construction

Date: 2026-12-04T23:57:46+09:00
Agent: Codex subagent engineered_asymmetry
Status: proved/agent

Here D is field duality. A negative square-zero coefficient is placed in the indicated cohomological degree.

## An arbitrary proper connective coefficient

Let k be a characteristic-zero field and Q a unital dg k-algebra with finite-dimensional nonzero total cohomology concentrated in nonpositive degrees. For every positive odd m, the Frobenius-cover construction gives an ordinary algebra Γ with an undersized projective-injective Wakamatsu tilting module eΓ and

    Γ/ᴸΓeΓ ≃ Q⊗ₖ Eₘ,        Eₘ=k[u]/(u²), |u|=−m.

Its ordinary quotient is H⁰Q, and the missing projective count is s(H⁰Q). The derived quotient has perfect right dual precisely when Q has perfect right dual, and the same equivalence holds on the left. In particular this includes dg coefficients with nonzero differentials or higher multiplications in a minimal model.

In the [scalar-vertex reduction](2026-12-04-233749-preserving-both-dual-perfection-tests-from-a-proper-connective-dg-algebra.md), every triangular enlargement contains the old per(Q) as a fully faithful enhanced subcategory. Indeed its old projective u=eT has endomorphism dg algebra Q since eTe=Q. Passing to the new perfect generator preserves this dg endomorphism algebra. Iterating and replacing the amplitude-zero algebra by its ordinary H⁰ gives a finite-dimensional ordinary algebra A and a bounded complex V of finite projective right A-modules such that End_A^•(V)≃Q. This inference uses the explicit enlargements and equivalences in that reduction.

Over Λ⊗A take the total complex P⊗ₖV, where P is the complete resolution with End_Λ^•(P)≃Eₘ. This complex consists of finite projectives and is exact since V is bounded and P is exact. Its regular dual is the tensor of their two regular dual complexes, hence exact too. Induce to the first sheet of the Frobenius cover of Λ⊗A as in [the ordinary coefficient construction](2026-12-04-234604-arbitrary-trace-quotients-of-undersized-wakamatsu-tilting-modules.md). Its endomorphism dg algebra is now

    End^•(P⊗V) ≅ End_Λ^•(P)⊗End_A^•(V) ≃ Eₘ⊗Q.

For the first isomorphism use that V is bounded, its Hom components finite-dimensional, and all the terms projective, so the Hom products over the indices of P commute with the finite sums in the V-indices and their tensor factors. The differentials and composition use the usual tensor signs. The induced complex stays totally acyclic and the two-sheet induction is fully faithful on its terms. Its cycle N is self-orthogonal since the displayed end has no positive cohomology. All conclusions about eΓ, the two ambient infinite regular dimensions, and the comparison between the derived quotient and these complete endomorphisms now follow by the same proofs. Restricting a perfect (Q⊗Eₘ)-module to Q preserves perfection, and DEₘ is free on either side up to a shift. This proves the two equivalences for the duals.

## Formal skew returns

Let B be any finite-dimensional algebra over any field, let M be a finite B-bimodule and let Q_t=B⊕M[t] be the square-zero dg algebra concentrated in degrees 0 and −t, with t≥1. Write A=B⋉M for the same ordinary square-zero extension. Then

    (DQ_t)_{Q_t} is perfect ⇔ (DA)_A has finite pd,
    _{Q_t}(DQ_t) is perfect ⇔ _A(DA) has finite pd.

Give A its ordinary internal grading 0,1 and take a minimal graded projective resolution of the graded dual DA. Its differential matrices have entries in rad B⊕M, which is the ordinary radical. Thus it also forgets to a minimal ordinary resolution. Give a generator at homological index i and internal weight w total degree −i−tw. Totalizing gives a semi-free dg projective resolution up to direct summands of the finite free cells in each stage. Its augmentation is exact since each weight is an ordinary resolution and the differential preserves weight. More explicitly the terms assemble by direct sums of the exact internal strands, and the weight is bounded below by the lowest weight of DA. It resolves the dg dual in the regraded sense. Reduction to the semisimple augmentation B/rad B kills all differentials. If there are infinitely many projective terms, the reduction has infinite total cohomology, impossible for a perfect object. A bounded graded resolution gives a finite perfect construction. The same argument applies to the opposite: the sign in the dg opposite does not change the multiplication, since a product of two elements of nonzero weight is already zero. The dual sign convention on a simple weight regrading gives isomorphic underlying graded one-sided modules.

In particular take the genuine skew return M={}_σ B_B for a noninvertible unital algebra endomorphism. For all t the dual of Q_t is not perfect on the left. If it is perfect on the right, B already has finite left and infinite right regular dimensions. For a proper idempotent endomorphism neither side of the dual is perfect. This is the preceding regrading combined with the [ordinary skew-dual-number theorem](2026-12-01-211541-finite-skew-dual-numbers-and-the-boundary-of-a-conductor-strip.md). The construction in the first part realizes the noninvertible action in an actual Wakamatsu quotient, even though the action is nonprojective on one side in general.

## Both actions factored through characters

There is a complete independent criterion for a pair of scalar actions, and more generally for every repeated external coefficient. Let U be a nonzero finite left B-module, V a nonzero finite right B-module, and M=(U⊗ₖV)ʳ with r≥2 indicating direct-sum multiplicity. With Q_t as above, one has exact equivalences

    (DQ_t)_{Q_t} perfect ⇔ DB, DU, V are right B-perfect and V⊗ᴸ_B U=0,
    _{Q_t}(DQ_t) perfect ⇔ DB, DV, U are left B-perfect and V⊗ᴸ_B U=0.

No projectivity of either coefficient action is assumed. Thus an asymmetry here requires an already asymmetric B. Indeed over a two-sided Iwanaga–Gorenstein B, finite projective and injective dimensions of finite modules coincide: each projective has finite injective dimension, each injective has finite projective dimension, and a finite resolution or coresolution gives the implication in either direction.

For the proof one may work with the ordinary algebra A by the regrading above. The [square-zero dual-regular formula](2026-10-07-094556-square-zero-dual-regular-test.md) says that finite right pd of DA is equivalent to perfection of DM on the right over B and perfection of every C⊗ᴸ_B M^{⊗ᴸ n}, with these latter complexes eventually zero. Here C is the cone of the canonical evaluation

    DM⊗ᴸ_B M → DB.

The first condition is precisely perfection of DU, because DM is a sum of copies of DU as a right B-module. Consider the component obtained by taking the dual of one of the r copies and the input from a different copy. Evaluation vanishes identically on it, including as a derived map, since the map factors through ordinary tensor followed by the ordinary pairing. This puts the shift by one of

    DV ⊗ₖ (DU⊗ᴸ_B U) ⊗ₖ V

as a direct summand of C. The middle complex has nonzero H⁰, dual to End_B(U). Complexes over k split as sums of their cohomology. Thus C contains V[1] as a right-module direct summand. Perfection forces V perfect, and eventual vanishing forces V⊗ᴸ_B M^{⊗ᴸ n}=0 at some n. This last complex is the sum of rⁿ copies of (V⊗ᴸ_B U)^{⊗ₖ n}⊗ₖV. A nonzero complex over a field has nonzero tensor powers, so V⊗ᴸ_B U=0. The source DM⊗ᴸ_B M is now perfect as a right B-complex: DU perfect makes its middle vector-space complex bounded and finite-dimensional, and V is perfect. Since the cone is perfect, DB is perfect too.

Conversely assume the four conditions on the right. Both the terms of the evaluation are perfect, hence so is C. The square M⊗ᴸ_B M vanishes. Tensoring the evaluation triangle with M therefore identifies C⊗ᴸ_B M with DB⊗ᴸ_B M. This is perfect because DB is right perfect, U finite, and V right perfect. The higher iterates vanish. The square-zero formula gives finite right pd of DA. Passing to the opposite gives the left equivalence.

For two characters χ,ψ:B→k, taking the underlying vector space of B with scalar left action χ and scalar right action ψ gives this exact criterion with U={}_χk, V=k_ψ, and r=dimₖB. The comparison retains both distinct actions. When χ=ψ, already V⊗_B U≅k and both dual tests fail if dim B≥2. For distinct characters the single condition V⊗ᴸ_B U=0 includes every higher Tor.

## Two retractions onto a common, possibly nonscalar algebra

Let C be a unital subalgebra of B and p,q:B→C unital algebra retractions of its inclusion. Set M={}_p B_q, writing p and q also for the composites with the inclusion. Put I=ker p and J=(p−q)(B) in C. This image is a two-sided ideal since both retractions are C-bilinear. If (DI)/(DI)J≠0, the right dual of Q_t fails to be perfect. If (DI)/J(DI)≠0, its left dual fails. In particular any proper retraction used on both sides gives two nonperfect duals over any B. So do two proper retractions that coincide modulo the radical of C.

As a C-bimodule B=C⊕I, giving two actual bimodule summands of M. In the right evaluation DM⊗ᴸ_B M→DB the component taking a dual functional on I and a vector in C is zero, since both actions preserve C. If the right dual were perfect, after tensoring with n further copies of M this evaluation would become an isomorphism for every sufficiently large n. Use the C-summand in every input copy of M. The selected entire derived summand goes to zero, and its H⁰ is its ordinary tensor product, because the modules are ordinary and derived tensor is right t-exact. The first junction tensors (DI)_p with {}_p C_q and gives DI with its right C-action pulled back along q. The next junction tensors C_q with {}_p C_q and gives C/J with the two exterior C-actions; indeed p and q coincide on C, and the remaining balancing relations impose exactly p(b)−q(b). The same quotient repeats at each later junction. Hence the selected H⁰ for every n≥1 is DI/(DI)J. This contradicts the required eventual isomorphism when nonzero. The opposite calculation gives DI/J(DI). For p=q proper, J=0, and when J⊂rad C both quotients are nonzero by Nakayama's lemma for nonzero finite modules.

For an actual pair of different nonprojective actions take B=k[x,y]/(x,y)², C=k[x]/x², p(x)=q(x)=x, p(y)=0 and q(y)=x. Then I=ky, J=kx, and both quotients of DI are k. The two actions on M factor through proper quotients, so neither is projective over the local B. Both duals fail for every t. Over characteristic zero this gives genuine noninvertible negative return actions inside the Wakamatsu quotient of the first part by using this Q_t as coefficient.

The two-sided retraction test covers the stated ordinary-tensor survival. It does not imply that two arbitrary retractions with nonradical difference always force a nonzero return, nor does it classify arbitrary indecomposable bimodules. No numerical or QPA computation was used.
