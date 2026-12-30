# An ordinary realization forces a bound on simultaneous infinitesimal variations

Date: 2026-12-16T13:28:51+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let k be a field of characteristic p>0, q≥2 even. Give the divided powers G=Γₖ(z_q) the zero differential. Then

    G cannot be REnd_A(X) for any finite-dimensional ordinary algebra A
    and any bounded complex X of finite-dimensional A-modules.

We allow a zigzag of associative quasi-isomorphisms, or a strictly unital A∞ equivalence. In particular the associative cochains of ΩS^{q+1} have no such realization by [the cubical model](2026-12-06-115528-ordinary-obstructions-for-the-divided-power-cochains-of-a-loop-space.md#a-normal-form-for-the-cochain-algebra). This answers the full cochain realization question left in the [transgression note](2026-12-06-113456-divided-powers-and-hochschild-transgression-in-positive-characteristic.md). The proof below concerns the enhanced algebra. One cannot in general replace it in the argument by its cohomology.

Here is the quantitative obstruction. For a dg algebra K consider the number of layers needed to build its diagonal K in D(K⊗Kᵒᵖ) from exterior products

    U ⊠ V = U ⊗ₖ V,

where U and V are **arbitrary** left and right dg modules over K. One layer allows sums, shifts, isomorphisms and direct summands. An extension of objects of bounds a,b has bound a+b. Again allow sums, shifts and summands. We need only upper bounds and obstructions to upper bounds. In particular we impose neither compactness nor boundedness on the modules occurring in a layer.

* For K=REnd_A(X) the diagonal needs at most the Loewy length of A after passage to an algebraic closure, working over that closure.
* For the zero-differential algebra on n divided-power digits the diagonal needs at least 1+⌊n/2⌋ layers. The same lower bound applies to any algebra admitting it as an augmented retract (even without augmentations), and more generally when restriction along a map to K has this diagonal as a summand of K.
* Thus a family of realizations of longer and longer formal digit algebras requires unbounded geometric Loewy length, even if the complexes, their amplitudes and the numbers of simples are arbitrary.

The proof combines two ideas. Compare the perfect exterior products in [Elagin–Lunts, section on diagonal dimension](https://arxiv.org/abs/1901.09461v2), local TeX `references/items/arxiv/1901.09461v2/source/arxiv-source.tex` lines 860–900, and the families in [Oppermann, Theorem 1 and Corollary 4.9](https://opperman.folk.ntnu.no/repdim.pdf), local text `references/derived/text/oppermann-lower-bounds-representation-dimension-2009.txt`. See also [AUS 63 on corners](../../auslander-questions/notes/2026-10-05-234129-corners-preserve-oppermann-lower-bounds.md). We prove the needed statements with unrestricted exterior factors and use a generic point with its derivations. This avoids any uniform finite presentation or generic freeness condition on these factors.

## 1. An upper bound from the radical

Field extension causes no difficulty. Resolve X by a bounded-above complex of finitely generated projectives. Hom into X commutes degree by degree with scalar extension since X is bounded. The map extending the endomorphisms of the resolution is therefore a quasi-isomorphism, by comparison with Hom into X on both sides. Now work over an algebraically closed field and pass to a basic algebra by Morita equivalence. Its radical J has J^l=0 for l at most the original Loewy length (a full corner has radical the corresponding corner). Split S=A/J=k^r by vertex idempotents.

The relative bar cochains E for S are a tensor algebra over S on V=J^∨ in degree one, with differential dual to multiplication of radical elements, up to the bar sign. Here the dual reverses the two vertex indices, with an optional overall opposite according to the module convention. This computes REnd_A(S) multiplicatively. Indeed the resolution has terms A⊗_S J^{⊗_S i} for left modules. Evaluating a cochain on a terminal segment gives its lift to an endomorphism of the bar resolution, with the cochain signs. Composing cuts gives concatenation, and projection to the augmentation identifies these lifts with all cochains. That projection is a quasi-isomorphism on Hom out of the resolution. One may switch sides throughout.

Let V_i annihilate J^{i+1} in J, for 0≤i≤l−1. Then V₀=0 and dV_i⊂V_{i−1}⊗_S V_{i−1} since a factor in J^i gives a product in J^{i+1}. Use the short exact sequence

    0 → Ω → E⊗_S E → E → 0.

As a graded bimodule Ω=E⊗_S V⊗_S E, by sending a marked letter to the difference of the cuts on its two sides. For each word these differences form a basis of the kernel of adding the cuts. The differential of a marked generator marks each letter of its differential in turn, by telescoping. The filtration by V_i is therefore a dg filtration with l−1 successive quotients given by sums of shifted vertex exterior products. The middle term gives one more layer. This proves the l bound for E.

Since X belongs to thick(S) by finite length and boundedness, P=RHom_A(S,X) is perfect over E and REnd_E(P)≃K. Indeed the comparison on derived maps holds on S and passes to shifts, cones and summands. With right E-modules and P^∨=RHom_E(P,E), apply

    P ⊗ᴸ_E (−) ⊗ᴸ_E P^∨.

It takes the diagonal to K as bimodule by duality for perfect P, and takes exterior products to exterior products. The factors need no longer be perfect over K. This is why admitting arbitrary factors matters. The same tensor argument along a quasi-isomorphism works in either direction, transporting both diagonal and exterior products. For an A∞ model the two-sided bar construction gives the same functors, or one can use a dg replacement. In the bar description a quasi-isomorphism gives a quasi-isomorphism on the successive quotients by word length and the filtration is an increasing union. These comparisons require no completion.

We will also use two consequences. Restricting left and right along D→K preserves the bound for the restricted bimodule. Extending on both sides along K→D gives the same bound for D⊗ᴸ_K D. In either case a diagonal summand for D inherits the bound.

## 2. A lower bound by changing parameters

This argument works for ordinary algebras D and complexes with grading modulo 2. Equivalently use pairs of vector spaces with an odd differential of square zero, with the usual homotopy and derived categories. If D originally has zero differential and only even degrees, direct-sum folding modulo 2 sends a diagonal bound as above to exactly the same bound for the underlying algebra in this category. It commutes with cones, direct sums, summands and exterior products. Cohomology folds by direct sums so quasi-isomorphisms are preserved.

Let L/k be any field extension. For a k-derivation δ of L put

    J_δ N = L[ε]/(ε²) ⊗_{L, a↦a+ε δ(a)} N

on complexes of left D_L-modules. The outside copy of L acts in the ordinary way, D acts on N. This is the middle term of a functorial exact sequence

    0 → N → J_δ N → N → 0,

where the first arrow multiplies by ε and the last reduces modulo ε. The functor is exact and takes quasi-isomorphisms to quasi-isomorphisms. The connecting morphism ξ_δ(N):N→N[1] is natural also after inverting quasi-isomorphisms. At scalar extensions from k it is zero by the section defined on a constant basis. More intrinsically, extend n↦1⊗(1⊗n) on the original complex by the outside L-action. The same holds on shifts, sums and summands.

Suppose the diagonal bound is l over k. Extend to L and tensor the resulting bimodules on the right over D_L with an arbitrary N, using derived tensor. Each exterior product becomes

    U_L ⊗_L (V_L ⊗ᴸ_{D_L} N),

a sum of shifts of a constant object since a complex over a field splits up to homotopy. The diagonal gives N. For our application N is an ordinary module in even parity. One can compute this functor simply by using the direct-sum folding of a projective resolution of N. This is K-flat by the increasing filtration by finite initial segments and exactness of filtered unions.

Consequently **every l successive parameter derivatives vanish** on N, composing with shifts. Indeed each derivative kills by postcomposition every map out of a one-layer object, by naturality. If U→W→V is a triangle and bounds a,b apply to U,V, a derivatives applied after a map out of W give a composite factoring through V. The next b kill it. This proves the assertion including sums and summands. The maps on shifted objects agree with shifts of the original maps up to sign.

We will detect nonvanishing by ordinary Yoneda products. Folding ordinary module maps and extensions gives injections

    Extⁱ_{D_L}(M,N) → Hom_{D₂(D_L)}(M,N[i]).

To see this, fold a bounded-above projective resolution of M. Maps from it to an acyclic complex are null-homotopic by choosing a homotopy successively on the projective terms starting with the top one, using surjectivity onto cycles at each stage. Thus it computes derived maps. Its Hom complex into N is the product folding of the ordinary Hom complex, whose cohomology is the product in each parity. The ordinary Ext classes occupy the indicated individual coordinates. Exact folding preserves the compositions and triangles giving Yoneda products.

## 3. Pairs of digits

Take D to be a tensor product of m factors D_i=k[x_i,y_i]/(x_i^p,y_i^p) and L=k(t₁,…,t_m). Set

    M_i = (D_i)_L / (x_i−t_i y_i),          M = ⊗_{i,L} M_i.

In the i-th factor the derivative with respect to t_i gives a nonsplit extension. On the middle module x_i−t_i y_i acts on the lift of 1 by ε y_i, which is nonzero since M_i=L[y_i]/y_i^p. On a split extension it would act by zero. On M the class is the exterior product of this class with the identities on all other factors, as one sees by substituting t_i+ε and leaving all other matrices constant. Their product for 1≤i≤m is nonzero by the tensor product formula for Ext. Indeed take finite-rank projective resolutions of the M_i, tensor them and take Hom into M. In each ordinary resolution degree there are finitely many terms and the product is the tensor of the nonzero degree-one classes up to sign. It stays nonzero after folding. Hence l>m.

Finally, the digits z_i=γ_{p^i} of G satisfy z_i^p=0, and monomials with each exponent less than p are a basis. This follows by comparing coefficients in (1+t)^a using the base-p expansion of a and (1+t)^p=1+t^p. Every initial segment is an algebra retract by setting all remaining digits to zero. Apply the restriction observation to 2m digits, for arbitrary m. This contradicts every finite bound and proves the result.

The same obstruction applies to **any** associative algebra admitting all these even dg retracts, and to a corner in any dg algebra having a perfect diagonal. For the latter, restricting a finite perfect diagonal resolution to the corner gives the required bound with arbitrary exterior factors. Thus [the conic presentation](2026-12-16-132034-a-conic-presents-quantum-divided-powers-as-a-corner-and-explains-the-missing-smoothness.md) at parameter 1 in characteristic p cannot be repaired by allowing nonfree restrictions to the same corner inside a smooth dg algebra.
