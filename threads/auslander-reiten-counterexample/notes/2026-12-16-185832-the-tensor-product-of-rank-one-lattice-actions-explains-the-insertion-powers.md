# Two coordinates on rank-one lattice actions and the tensor origin of insertion powers

Date: 2026-12-16T18:58:32+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The insertion powers in [the first higher differential](2026-12-16-184816-the-trace-of-three-matrices-gives-a-nonzero-higher-cup-differential-at-every-prime.md) have a tensor interpretation. It involves exactly the multiplication law (1+s)(1+t) in a group ring. Two simple calculations with the same rank-one objects use two different coordinates. One makes the tensor product additive. In the other one **derived maps** are obtained by subtraction followed by exterior multiplication. The conversion between the coordinates sums the trees.

Compare the twisting sequences and the insertion products of [Lin and Miller Eismeier](https://arxiv.org/abs/2108.00984v3), especially `references/items/arxiv/2108.00984v3/source/torus-formulas.tex` lines 18–24, 35–63 and `torus-mu.tex` lines 1–26. We give a direct calculation on Koszul resolutions. We use the class of complexes described below and prove the tensor and restriction formulas without assuming any Floer or Hirsch algebra comparisons.

## 1. The objects and coordinates

Let k be any commutative ring, L a free abelian group of finite rank d, S=k[L] and R=k[u] with |u|=−2. Work with dg S[u]-modules, with cohomological grading. Consider those with cohomology R as a graded R-module, on which L acts trivially on cohomology. Isomorphism means derived isomorphism. Their tensor product is derived over R with the diagonal L-action.

Fix an ordered basis of L and write S=k[g₁^{±1},…,g_d^{±1}]. Let eᵢ be the corresponding dual coordinate in E=Λ*(Hom(L,k)). Denote by T the finite parameter module

    T = ⨁_{j≥1} uʲ E^{2j+1}.

Its elements F have total degree one. Let P=S⊗Λ(θ₁,…,θ_d) be the Koszul resolution of the trivial module k, |θᵢ|=−1. Let eᵢ also denote contraction on P in the θᵢ direction. These operators give the exterior algebra with our composition convention. Set

    P_F = ( P[u],        d_F = Σ_i (gᵢ−1)eᵢ + F(e) ).

It is a complex, since odd elements of an exterior algebra have square zero integrally. The following statements hold.

1. Every object above is P_F for a unique F. There are simultaneous dg comparisons, compatible with composition,

       RHom_{S[u]}(P_F,P_G) ≃ ( E[u],    (G−F)∧− ).                           (1)

   In particular the maps here use the difference of the coefficients written in the differential.
2. There is a triangular integral polynomial change of coordinates a↦A(a) on T. For a cubic input u a₃ it is Σ_j uʲ a₃^{∘j}. In general expand a in ordered odd monomials including their u powers and sum over nonempty unordered collections forming an incidence tree, using the signed substitutions of the [one-letter rule](2026-12-16-184816-the-trace-of-three-matrices-gives-a-nonzero-higher-cup-differential-at-every-prime.md#1-grouping-the-trees-one-letter-at-a-time). Include the singletons. Then

       P_{A(a)} ⊗ᴸ_R P_{A(b)} ≃ P_{A(a+b)}.                                  (2)

   Thus the isomorphism classes form an abelian group, with inverse given by negating a.
3. The additive coordinate a is natural for **all** homomorphisms of free lattices. The induced map on it is the ordinary pullback of alternating forms, over any k. In particular (2) makes sense independently of the basis. By contrast the strict Koszul formula uses the chosen gᵢ.
4. All the comparisons on mapping complexes in (1) remain true after inverting u for the corresponding inputs. Neither the classification nor the uniqueness assertion is made for arbitrary objects introduced only after periodicization.

The tree rule is triangular for the u-adic filtration, since only singletons can contribute to a new coefficient involving the highest power currently under consideration. Its inverse is thus polynomial over ℤ by finite recursion. In particular there are no factorial denominators in this parametrization.

## 2. Normal forms and maps

The complex P_F is a finite cell module over S[u] by the number of θ's. It is also free up to quasi-isomorphism over R, with a quasi-isomorphism R→P_F taking 1 to 1. Indeed reduce first modulo u, where P resolves k by the regular sequence gᵢ−1, and use powers of u, finite in each total degree. The action of gᵢ on that class is trivial by the differential of θᵢ. The same bounded filtration argument applies below to finite free graded modules with bounded basis degrees.

Contractions give an actual map from the right side of (1) into Hom(P_F,P_G). Its Hom differential is exactly the indicated left multiplication by the graded commutation rule. At u=0 augmentation of the target resolution gives the standard exterior calculation. Indeed products of distinct contractions evaluate on the corresponding θ monomials by ±1, so give a basis after augmentation. This proves (1) by the filtration. The lift by contractions respects all compositions. A degree-zero map giving an isomorphism must be represented on this model by an element with unit scalar term, by reduction modulo u. Such an element is invertible because the positive exterior degrees are nilpotent. Its cycle equation therefore forces G=F. For localization at u use flatness and finite cells.

For existence, take an object M of the indicated class. First use a semifree replacement over S[u] and truncate above zero by retaining the cycles in degree zero. We may thus take M bounded above by zero with u injective. Then M/uM has cohomology k with trivial action. Choose an S-chain map P→M/uM inducing the chosen identification. Such a map exists since P is bounded projective. Seek a lift ψ:P_F→M. At step j≥1 lift the preceding map arbitrarily modulo u^{j+1}, for now leaving the j-th coefficient of F zero. The map error divided by uʲ is a cocycle of degree 2j+1 in Hom_S(P,M/uM), since both differentials square to zero. Its class is represented uniquely by the initial map composed with a degree 2j+1 exterior contraction combination. Choose this as the j-th coefficient of F, absorbing the error class, and use a map correction of order j to remove the boundary that remains. All lifts exist on the free basis. The procedure terminates: the source has only the finite set of θ basis degrees and uʲM lies in degrees ≤−2j. The resulting chain map is a quasi-isomorphism since it carries the chosen generator on H⁰ to a generator, as detected by reduction. This proves existence even when k has torsion.

## 3. Tensoring by one monomial

Use P_a on the first factor for one term a=c uʲ e_J, |J|=2j+1, and P_F on the second. Denote the respective group variables by Xᵢ,Yᵢ and the contractions by αᵢ,βᵢ. The diagonal action has variables 1+sᵢ=XᵢYᵢ. Write tᵢ=Xᵢ−1. The coefficient ring is the Laurent extension of the diagonal ring by the units 1+tᵢ. As a graded module the tensor complex is a free rank-one module over the full exterior algebra of contractions over this ring, generated by the product of all the top θ's, of degree −2d. Its differential is left multiplication by

    Σ_i ((Xᵢ−1)αᵢ + (Yᵢ−1)βᵢ) + a(α)+F(β).

Writing a complex in this way is only a change of basis for a module. An automorphism of this graded algebra fixing S[u] where S acts diagonally gives an isomorphism by applying it to the multiplier and to the coefficients of each vector. Introduce new contraction letters hᵢ,eᵢ by

    αᵢ = hᵢ+eᵢ,            βᵢ = (1+tᵢ)eᵢ.

The linear term becomes Σ_i(tᵢ hᵢ+sᵢ eᵢ). Expand

    F((1+t)e)=F(e)+Σ_i tᵢ ρᵢ(t,e)

by telescoping monomials, taking the indices of J first. A monomial F_I of F contributes to ρᵢ only for i∈I and contributes exactly F_I times the product of (1+t_l) for earlier l in I. In particular ρᵢ(0,e)=eᵢ∂ᵢF. Put h′ᵢ=hᵢ+ρᵢ(t,e). This is an invertible exterior change, since each ρᵢ is odd, of total degree one and independent of h. The differential now has multiplier

    Σ_i(sᵢ eᵢ+tᵢ h′ᵢ) + F(e) + a(e+h′−ρ).

The last summand at h′=0 is independent of t. Indeed any t_l from ρᵢ with i in J comes from an earlier l in J, and the same monomial also contains e_l. The l-th factor of a already contains e_l, even if its correction is selected, so that term is zero. Consequently

    a(e+h′−ρ) = a(e−ρ(0,e)) + Σ_i Cᵢ h′ᵢ

for some even elements Cᵢ of total degree zero in exterior degree at least two. Absorb these by the change t′ᵢ=tᵢ+Cᵢ fixing e,h′ and the diagonal variables. The new 1+t′ᵢ are units. This change is invertible as it is the identity on the associated graded for the finite exterior filtration. The new multiplier is the sum of

    Σ_i t′ᵢ h′ᵢ,                 Σ_i sᵢ eᵢ + F(e) + a(e−ρ(0,e)).

The first part gives the ordinary Koszul complex in the additional Laurent variables. Its sole cohomology is on the product of the h′ᵢ, with t′=0. To remove it one can insert this product using representatives independent of t′. The map is a quasi-isomorphism since the Koszul contraction onto that line is split over the coefficient ring, or by tensoring its comparison with the finite free second complex. The surviving generator has degree −d as required. This proves

    P_a ⊗ᴸ_R P_F ≃ P_{ F(e) + a(eᵢ−eᵢ∂ᵢF) }.                              (3)

The calculations do not use invertibility of any integer in k.

## 4. Trees and addition

In (3) each letter of the new monomial either remains in place or is replaced with a minus sign by a term of F containing that letter. If two inserted terms share another label their product vanishes. If one meets another letter of J the same thing happens, since that letter remains present even when replaced. Thus (3) adds all trees containing the new vertex, with disjoint branches rooted at distinct letters of J. Here the vertex is the new **monomial** in the incidence graph. Each branch at a given letter can itself contain several monomials meeting at that letter. Removing the new vertex recovers exactly these components, giving coefficient one for each such choice. The signs are precisely signed substitutions, the same as in the one-letter rule. The argument applies to all the odd monomials being used, whose degrees are at least three.

Tensor the separate monomials of a general a. By induction (3) gives P_{A(a)}. Repeated copies of the same monomial simply add their coefficients, since two copies cannot appear together in a tree. Commutativity and associativity of the derived tensor product now give (2). This also proves the additive group description for arbitrary k and not just for torsion-free coefficients.

## 5. Restriction to sublattices and arbitrary lattice maps

Pullback of actions along any lattice homomorphism preserves the class of objects in §1 and commutes with tensor over R. It therefore acts additively in the a coordinates. We first verify a leading-coefficient fact. If the source twist starts with uʲ a_{2j+1}, the image has lower terms zero and its j-th coefficient is the usual pullback of a_{2j+1}.

Indeed the restricted untwisted Koszul resolution still resolves the trivial module. Lift the identity from the new Koszul resolution to this resolution, keeping the map unperturbed through order j−1 in the existence proof of §2. The first error is composition with the old contraction at order j, so its class is precisely restriction in Ext of the trivial module. That restriction is ordinary exterior pullback: degree-one classes are additive homomorphisms of the lattice to k and all products are preserved. In the Koszul convention one can identify the degree-one generators by the extensions on which gᵢ−1 sends a lift of the quotient generator to the corresponding scalar in the submodule. The triangular change between F and a does not affect this leading term.

Multiplication by a positive integer m on a lattice acts on any **single** summand of exterior degree h=2j+1 by m^h. First take a basis monomial. It comes from a lattice of rank h by coordinate projection, where there is no higher possible term. Projection back to the larger rank retains exactly the chosen monomial, by taking the exterior tensor of its Koszul complex and the untwisted one for the other coordinates. Dilation commutes with projection, proving the assertion, and additivity handles sums.

Now use an integral torsion-free coefficient ring. Dilation by two commutes with any given lattice map. It follows that an additive image of the summand of degree h cannot have any component of degree l≠h, since this component is killed by 2^l−2^h. Thus the leading-coefficient formula is the entire transformation. Finally use a polynomial ring over ℤ in the input coefficients and change scalars to any k. The isomorphisms just proved on the polynomial ring persist under derived base change since the representing Koszul complexes are free over the coefficient ring up to the bounded-cell filtration, also after restriction. The change of coordinates is integral. This proves the general naturality statement.

One consequence of (1) and (2) is that exterior multiplication by A(b)−A(a) and by A(b−a) give quasi-isomorphic complexes. Indeed tensoring both inputs by P_{A(−a)} is an equivalence. This explains why ordinary subtraction appears in mapping calculations even though the tensor law in the same coordinates is nonlinear.
