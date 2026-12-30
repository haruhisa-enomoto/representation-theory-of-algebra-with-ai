# Formality of the fibre with scalar answer or the nonzero Jordan commutator

Date: 2026-12-16T13:02:24+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let k be a field, q≥2 even, R=Λ(c) with |c|=q+1. Suppose E is a dg algebra over the strict graded central R, free as a graded R-module, with nonnegative fibre K=E/cE. Write H=H*(K), with its [central connecting derivation](2026-12-16-125624-central-odd-sphere-transgression-forces-divided-powers-and-negative-hochschild-classes.md) ∂ of degree −q. Suppose either

* H*(E)=k, or
* H*(E)=k[v] with |v|=q and [u,v]=−a v² for ∂u=1 in H and a≠0.

Then E has the following strictly unital A∞ model over R,

    R⊗H,                d x=c ∂x,               ordinary product.          (1)

In particular K is formal. In the first case the fibre is the divided-power algebra as an enhanced associative algebra. In the second case it is the [algebra of higher differential operators or one of its forms](2026-12-16-125850-divided-powers-or-the-differential-operators-on-the-multiplicative-group.md) in positive characteristic, and the Jordan plane in characteristic zero. The formal conclusion is relative to the sphere action. It does not assume equivariance of an initially chosen minimal model.

The proof of the second case uses the fact that the infinitesimal translations on the torus act freely on most of the polynomial coefficients in the Hochschild calculation. We make this precise in §3. The vanishing argument there is specific to the nonzero commutator.

## 1. Straightening the connecting operation

Use the cohomological suspension [1] and the tensor coalgebra on suspended elements, with length zero included. A∞ products are the components of a degree-one square-zero coderivation, with zero nullary part. Work first on H with the higher operations transferred from K, transferring also the first-order perturbation by c. More explicitly choose a contraction of K to its cohomology over k with unit included among the representatives. Choose a graded splitting of E, preserving the unit. Extend the contraction to R, then perturb by the c term of the differential. The perturbation of the differential on R⊗H is exactly c∂. All corrections involving two perturbations vanish by c²=0. Transfer the product by the ordinary nonsymmetric tensor trick over R.

For specificity, if i,p,h are the inclusion, projection, and contracting homotopy with dh+hd=1−ip and h²=hi=ph=0, and δ is the correction to the differential, the new maps are i−hδi, p−pδh, h−hδh. These formulas follow by multiplication using δhδ=0. The tensor homotopy on words applies h at one slot, ip on the preceding slots and identity on the following slots, using the corrected contraction and suspension signs. Its differential telescopes to the difference from the tensor projection. Perturbing on words by the suspended product gives the binary-tree transfer, with inclusions at leaves, product at vertices, homotopy on internal edges and projection at the root. Equivalently solve the inclusion recursively by taking the homotopy of its product defect, and use the projection of the same defect for each operation. The identity 1−ip=dh+hd cancels the internal edges and associativity cancels the two orders of adjacent multiplications. Only shorter words occur. The unit identities and the side conditions kill every higher tree with a unit input. This argument uses only a contraction and ordered tensors, with no division. For the transfer formulas see [Berglund, tensor trick and §12](https://arxiv.org/abs/0909.3485v2), local TeX `references/items/arxiv/0909.3485v2/source/arxiv-source.tex` lines 356–365 and the section beginning at line 976.

The transferred coderivation has the form b+cA, with b minimal, A of degree −q, [b,A]=0 and A₁ the suspension of ∂, up to suspension sign. Use the same sign throughout. By the parity calculation ∂ is surjective, vanishes on the unit, and H is concentrated in nonnegative multiples of q. A coalgebra automorphism with identity linear part can conjugate A to its unary part. Here are details that also ensure strict units.

At arity n≥2 suppose the lower nonlinear parts have already been removed. On normalized maps f from n suspended inputs to one output the equation to remove Aₙ is

    ∂ f − f ∂_inputs = g,

where g is ±Aₙ and ∂_inputs is the sum over slots. The maps f have degree zero. Use a homogeneous right inverse s of ∂. A solution is the locally finite series

    f=Σ_{j≥0} s^(j+1) g ∂_inputs^j.

Indeed the differential expression telescopes, since ∂s=1. The series terminates on each input by degree, and vanishes when any input is a unit. This supplies the n-th component of the required automorphism, changing no lower terms. The infinite composition is finite on every word. After this change b commutes with ∂ strictly and still has its original binary product.

For the scalar case this finishes the proof. Each higher product on positive inputs has positive output degree, at least nq+2−n at arity n. Induct on the input degree. Applying ∂ to that output gives zero by strict commutation, lower degrees and the strict unit. Since the kernel consists of the scalars the output is zero. This proves (1).

## 2. The equivariant obstruction groups

In the second case work in weights, so v and u have weight one. Let Γ be the divided-power Hopf algebra of [the filtration](2026-12-16-125624-central-odd-sphere-transgression-forces-divided-powers-and-negative-hochschild-classes.md#1-the-filtration-forced-on-the-fibre), now with γ_j of weight j. A multilinear cochain commutes with ∂ exactly when it is a Γ-comodule map for ρ(x)=Σ ∂ⁱ(x)⊗γᵢ, by the iterated Leibniz formula. Let HH^n_∂(H,H)_r mean the cohomology in arity n of normalized equivariant Hochschild cochains, of internal weight r. We claim

    HH^n_∂(H,H)_r=0              for n≥3 and r>2−n.                       (2)

Then an arity n≥3 operation after all previous higher ones have been killed is a cocycle of weight (2−n)/q if that is an integer, and is zero otherwise. In the integer case it is a coboundary by (2). Remove it by an automorphism with the indicated equivariant (n−1)-st component, which commutes with A₁. The procedure converges by word length and gives (1). As usual the first nonbinary Stasheff identity is precisely the Hochschild cocycle condition, and conjugating by the new component adds its Hochschild coboundary with sign depending on direction.

We may verify (2) after scalar extension to a splitting field. Indeed extend any cochain defining a class, solve the equivariant coboundary equation there, then restrict the inputs and project the coefficients by a k-linear retraction of the extension field onto k. This commutes with all the equations defined over k, including ∂. Thus infinite products of cochain spaces cause no scalar-extension issue.

In the split case write B=k[v]. We have the smash product H=B#Γ with section γ_i↦aⁱ ∂_w^[i] in the [operator model](2026-12-16-125850-divided-powers-or-the-differential-operators-on-the-multiplicative-group.md#5-the-split-form-as-actual-operators). In characteristic zero use uⁱ/i! for the same section. It is multiplicative by the Hasse formula and comodule linear. The action of Γ on B is given by the coefficients of the formal substitution

    σ_z(v)=v/(1+a v z).

Indeed conjugating by the generating series of the section gives this substitution, so the smash product multiplication follows directly. The coaction of H is the coproduct on the Γ factor.

Write L=Bᵉ#Γ for the diagonal action on the enveloping algebra. We justify the identification

    HH^n_∂(H,H)_r = Ext^n_L(B,B)_r,                                     (3)

with graded resolutions allowing the indicated weight of maps. Consider H-bimodules with compatible right Γ-coaction. Taking coinvariants gives a B-bimodule N with Γ-action by conjugation with the section. In coproduct notation the action of h is Σ h₁ n S(h₂), using the section implicitly and S for the antipode. The two B-actions are compatible with this action by the coproduct, exactly an L-module. Conversely from N take N⊗Γ with coaction on the second factor, the ordinary right Γ-multiplication there and diagonal left Γ-action. Left B acts on N alone and the right rule is

    (n⊗h)b=Σ n(h₁·b)⊗h₂.

The crossed product and antipode identities give commuting left and right actions. These operations are inverse. On any such bimodule M multiplication N⊗Γ→M has inverse m↦Σ m₀ S(m₁)⊗m₂ by the iterated coaction, as one checks by cancelling adjacent antipode pairs. Both constructions are exact by this equivalence. The regular bimodule corresponds to B.

For (3) it remains to justify using the normalized bar in this equivariant category. Its terms are H⊗V⊗H for the tensor powers V of H/k as comodules. Induction from comodules is exact and left adjoint to forgetful restriction. Hence restriction preserves injectives. The target H is cofree B⊗Γ on restriction, thus injective as a graded comodule by the cofree adjunction with graded vector spaces. Each bar term consequently has zero higher Ext into H by derived adjunction. The bar is exact by the ordinary contracting homotopy on underlying complexes. It therefore computes these Ext groups by the first-quadrant resolution argument. Its Hom complex is exactly the normalized equivariant cochains in (3).

## 3. Functions and vector fields

Use the equivariant resolution

    0 → I → Bᵉ → B → 0,                  I=(v_l−v_r).

For X=I or Bᵉ one has

    Ext^j_L(X,B) = Ext^j_Γ(k, Hom_{Bᵉ}(X,B))

as internally graded groups, with Γ acting on Hom by conjugation. Indeed tensor a free Γ-resolution of k over the field with X, using the diagonal Γ-action. Its terms are L-projective since X is Bᵉ-free. For a copy of Γ the identification with L⊗_{Bᵉ} X sends (b#h)⊗x to Σ b(h₁·x)⊗h₂, with inverse given by the antipode. Ordinary tensor–Hom adjunction gives the displayed formula.

The two coefficient modules are as follows.

* For X=Bᵉ they are functions B. The action on vʳ is vʳ(1+a v z)^(−r). The subspace vB is a free Γ-module generated by v since the zⁱ coefficients on v are (−a)ⁱv^(i+1). The remaining summand is the trivial k of weight zero.
* For X=I they are vector fields B d/dv, the vector field generator of weight −1 sending v_l−v_r to 1. Its transformation is obtained by applying the inverse substitution on I and then the substitution on B. Since σ_z(v_l−v_r)=(v_l−v_r)/((1+a v_l z)(1+a v_r z)), the action on vʳ d/dv multiplies the monomial by (1+a v z)^(2−r). The terms with r≥3 give a free Γ-module on v³ d/dv. The other three terms form a submodule in weights −1,0,1.

In characteristic p the graded Ext from k to a shifted copy of Γ vanishes in every fixed internal weight. For detail write Γ as the union of the subalgebras Γ_N on indices <N=pˢ. These are truncated polynomial rings on the base-p digits by digit multiplication, graded Frobenius with socle index N−1. The full algebra is free over each Γ_N, a direct sum of shifts by multiples of N. Thus Ext^j_{Γ_N}(k,Γ) vanishes for j>0 by the Frobenius pairing and finite free resolutions in each homological degree. The degree-zero Hom in any fixed internal weight vanishes for N large by the socle bound. Take the inverse limit of the normalized cochain complexes for these subalgebras with fixed coefficient Γ. Their restriction maps are surjective on terms by extending linear maps of graded vector spaces. Their limit is the cochain complex for Γ. The usual product difference sequence (1 minus the transition shift on the product of complexes) is exact, and on cohomology the systems are eventually zero in each degree and weight. This proves the assertion. In characteristic zero Γ is polynomial on γ₁ and all its Ext of order ≥2 vanish, which suffices here.

For the remaining bounded coefficient modules, normalized bar inputs of length j have weight at least j. Therefore the functions give zero in internal weights >−j and the vector fields in weights >1−j. In the exact sequence for B the two bounding groups for Ext^n_L(B,B) use functions at j=n and vector fields at j=n−1. Both vanish when n≥3 and r>2−n. This proves (2).

In particular the higher operations cannot change the preceding split operator model into a smooth dg fibre. For a=0 the action on functions and vector fields is trivial, so the free summands in this proof disappear. We make no analogous formality assertion for that case.
