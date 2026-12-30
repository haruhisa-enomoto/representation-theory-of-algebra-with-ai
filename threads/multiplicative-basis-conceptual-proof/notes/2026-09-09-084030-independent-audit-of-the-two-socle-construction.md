Date: 2026-09-09T08:40:30+09:00
Agent: Codex, preserving the independent report by `/root/finite_no_gap_audit`

# Independent audit of the two-socle construction

Date: 2026-09-09T08:37:14+09:00
Agent: Codex, independent audit agent `/root/finite_no_gap_audit`

The argument in [the two-socle proof](2026-09-09-084030-two-socle-elements-give-consecutive-lengths-and-families.md) passes this bounded correctness and dependency audit. Its ideal-lattice reduction, operator-retaining representation embedding, both consecutive-length flag arguments, and final distributive obstruction are valid in the stated split setting. I found no unresolved mathematical gap.

The principal conclusion is the following. If a finite-dimensional split basic algebra has a nondistributive lattice of two-sided ideals, then it has an indecomposable module in every positive dimension. A quotient with a pair of independent radical elements annihilated by the radical on both sides also supplies an exact faithful representation embedding from finite-dimensional k[t]-modules, multiplying dimension by d−1, where d is the dimension of the selected indecomposable projective over that quotient. Over an infinite field, the displayed Jordan-block family gives infinitely many isomorphism classes at each dimension n(d−1). For split nonbasic algebras the invariant transported by Morita equivalence is composition length.

This is an agent correctness audit of the reconstruction, not owner checking or a novelty assessment. The candidate and the cited primary-source passages were the mathematical evidence. Neither the preceding finite-type proof nor its audit status was used. No computation was used. I read no canonical mathematical status records for this audit and changed no candidate or canonical file.

Two clarifications were incorporated by the lead during this audit and checked in their final form: the polynomial bimodule is a (k[t],B)-bimodule free on the left, and the literal socle-corner ideal statement in the final obstruction is qualified by “split basic.” Both final formulations are correct.

## 1. The ideal-lattice reduction

For primitive idempotents e,f in a split basic algebra A, the corner rings E=eAe and G=fAf are local with residue field k, and their radicals are eJe and fJf. Put L=E⊗_k G^op. The sum of the two tensor radical ideals is nilpotent, since these ideals commute and each is nilpotent. Its quotient is k. Hence L is local with residue k and this sum is rad L. Consequently the displayed recursion

```text
R_0=eAf,
R_(i+1)=(eJe)R_i+R_i(fJf)
```

is exactly the radical filtration of the finite L-module eAf.

The one-dimensional-layer argument is correct. If all nonzero radical layers have dimension one and U is a nonzero subbimodule, take the largest i for which U⊆R_i. Its image in R_i/R_(i+1) is nonzero. Choose u in U with nonzero image. Then R_i=Lu+(rad L)R_i, so Nakayama gives R_i=Lu⊆U. Thus U=R_i. This proves that the corner's subbimodules form a chain, without a classification of distributive algebras.

For an ideal I, the family (eIf) determines I because I is the direct sum of its idempotent corners. The map preserves sums and intersections. Therefore if all corners have chain subbimodule lattices, the ideal lattice embeds as a sublattice of a product of chains and is distributive. The contrapositive supplies a corner with a radical layer of dimension at least two. For e≠f, the entire corner lies in J; for e=f, its zeroth layer is k, so the selected layer has positive index. In either case v,w can be chosen in J.

The saturation by the **two-sided ideal** K does not inadvertently kill their independent classes. In particular,

```text
e[A(Jv)A]f = (eAJe)vG = (eJe)vG ⊆ R_(l+1),
e[A(vJ)A]f = Ev(fJAf) = Ev(fJf) ⊆ R_(l+1).
```

The same calculation applies to w. Saturating R_(l+1) gives ER_(l+1)G⊆R_(l+1). These are all generators of K, so eKf⊆R_(l+1). Since v,w are independent modulo R_(l+1), their images remain independent modulo K. Every generator of K lies in J, hence K⊆J. The selected idempotents remain nonzero and primitive in A/K, and its radical is J/K. The images of v,w are annihilated on both sides by this radical. The quotient is still split basic.

This proves the entire needed nondistributive reduction. No equivalence involving cyclic corner modules, no finite-ideal-lattice criterion, and no distributive-algebra classification is imported from the sources.

## 2. The exact functor and recovery of the operator

Write P=eB. The subspace of relations in P⊗V is a B-submodule because v,w have the same right endpoint and are annihilated by J on the right. The map z↦w⊗z−v⊗Tz is injective: its w-coordinate is z. Its image therefore has dimension dim V. A fixed basis of P containing v,w gives a common complement P' by deleting w, and elimination identifies the quotient naturally, as a vector space, with P'⊗V.

An intertwiner C satisfying CT=SC induces 1_P⊗C on the quotients. Under the chosen complements this is exactly 1_(P')⊗C. Hence the functor is k-linear, exact, and faithful, and its dimension is (d−1)dim V. Exactness here follows directly on underlying vector spaces; no assertion that all quotient functors are exact is being made.

All relations lie in the radical of P⊗V, so the quotient's top is S_e⊗V. The map i_V(z)=v⊗z is injective, because the relation space has zero intersection with v⊗V. Multiplication by v and w kills the radical of the quotient since Jv=Jw=0, so it depends only on the top. These operations give i_V and i_VT, respectively. When e≠f, this is a statement about the corresponding vector spaces; multiplication by v is not being asserted to be a B-linear map S_e→S_f.

For a B-map h between two image modules, let C be its induced top map. Multiplication by v gives hi_V=i_WC, and multiplication by w gives i_WCT=i_WSC. Injectivity of i_W yields CT=SC. Conversely F(C) is a lift of every such intertwiner.

Thus the induced map on endomorphism rings is a surjection with section F. A map in its kernel sends the whole module into its radical. If h is such a map, then h(MJ^a)⊆MJ^(a+1). Products of sufficiently many kernel maps vanish, so the kernel is a nilpotent ideal. For an indecomposable finite-dimensional k[t]-module its endomorphism ring is local; a ring with nilpotent kernel and local quotient is local. Therefore F preserves indecomposability. An isomorphism between two image modules induces an invertible intertwiner on their tops, so F reflects isomorphism classes. Fullness is neither asserted nor needed.

For T=J_n(λ), its endomorphism algebra is k[t]/((t−λ)^n), equivalently k[u]/(u^n), over every field k. It is local, and distinct values of λ give distinct minimal polynomials and therefore nonisomorphic source modules. The conclusion about their images follows. No classification of all k[t]-modules or all matrix pencils is required.

The affine-matrix assertion is also literal. Multiplication by any b∈B has fixed scalar coefficients in the chosen basis of P; in the quotient, its w-coefficient is replaced by v⊗T. Consequently every action matrix is of the form A_b⊗I+C_b⊗T, with fixed scalar matrices A_b,C_b. Substituting J_n(λ) makes every entry a polynomial of degree at most one in λ.

The final bimodule convention is consistent with right modules: `Q=(P⊗k[t])/k[t](w⊗1−v⊗t)` is a (k[t],B)-bimodule, free of rank d−1 on the left. The functor is V⊗_(k[t])Q. Its relation becomes w⊗z=v⊗Tz after the natural factor interchange over k.

## 3. The quotient flag and its endomorphisms

The seam vectors w_i−v_(i+1) are independent, and both U_0 and U_0+kw_n meet H=span{v_1,…,v_n} trivially. This follows by comparing the independent w_i-coordinates in P^n. These spaces are semisimple B-submodules contained in MJ.

For an admissible U, the quotient N_U has top spanned by x_1,…,x_n, and the vectors v_1,…,v_n remain independent. If U=U_0, the extra vector w_n remains independent from H; if U≠U_0 under the stated hypotheses, w_n is zero. Both alternatives are sufficient for the same flag calculation.

Indeed, for R(L)={y:yv∈Lw}, multiplication by v identifies the top coordinates with H. Multiplication by w sends x_i to v_(i+1) for i<n, and sends x_n either to zero or to a vector independent from H. Intersecting its image with H removes the first top coordinate. Iteration gives

```text
R^j(N_U)=span{x_(j+1),…,x_n}+N_UJ  (0≤j≤n−1).
```

The operation is monotone in L, and hR(L)⊆R(hL) for any module endomorphism h. It follows inductively that every endomorphism preserves every space in this flag. Its top matrix is therefore triangular in the direction stated in the candidate.

Applying the endomorphism to each seam identity x_iw=x_(i+1)v forces equal diagonal entries by comparing v_(i+1). The possible independent w_n term in the U=U_0 case does not affect that coefficient comparison. Subtracting the common scalar gives an endomorphism nilpotent on the top, hence nilpotent on the module: a sufficiently high power sends N_U into N_UJ, and iteration reaches zero. A scalar-plus-nilpotent idempotent is either zero or identity, over any field. Therefore N_U is indecomposable.

The prescribed first step U_0⊂U_0+kw_n in the quotient flag is valid and important. The difference is a one-dimensional simple module. It can be followed by a composition series of U_*/(U_0+kw_n). Every later term contains w_n and remains disjoint from H, so the indecomposability criterion applies to every quotient in the flag. An arbitrary first refinement step would not have been justified by that criterion.

## 4. The maximal quotient, its socle, and the submodule flag

A maximal U_* exists in the stated finite-dimensional family. Its quotient N is indecomposable by the preceding argument, and H injects into soc N.

If a simple submodule S of N is not contained in NJ, then S∩NJ=0. In a split basic algebra the span of the complete primitive idempotents is a semisimple subalgebra isomorphic to a product of copies of k and complements J. Choose a complement to S for that subalgebra containing NJ. It is stable under J because all multiplication by J lands in NJ, so it is a B-submodule complement. This splits off S, contradicting the indecomposability of N and its top dimension n≥2.

If S⊆NJ, its inverse image I in MJ properly contains U_*. Maximality implies I∩H≠0. Since U_*∩H=0, this intersection maps nontrivially into S. Simplicity forces S⊆H. Therefore soc N=H.

The submodule V_0 generated by x_1,…,x_(n−1) contains every v_i, including v_n=x_(n−1)w. Thus every V in the displayed interval has socle H. Its common annihilator K_V of v,w is precisely V∩NJ: modulo NJ, V has only the first n−1 top coordinates, and multiplication by v is injective on their span. This K_V is preserved by every endomorphism of V, even though V∩NJ need not equal the radical VJ. The argument correctly uses K_V and does not confuse those two spaces.

Within V, the same calculation yields

```text
R^j(V)=span{x_(j+1),…,x_(n−1)}+K_V  (0≤j≤n−2).
```

Hence every endomorphism is triangular on V/K_V. The internal seams force a common diagonal scalar a, and multiplication by v gives the same scalar on the diagonal of span{v_1,…,v_(n−1)}. Since the last generator has image ax_(n−1)+r with r∈K_V, the final seam gives φ(v_n)=a v_n. Thus φ−a is nilpotent on all H. Fitting decomposition shows it is nilpotent on V: a nonzero finite-length summand on which it is invertible would have a nonzero socle. This proves indecomposability for the whole submodule interval, including n=2.

The dimensions then match exactly. The quotient flag supplies every integer from dim N to L_n=nd−(n−1). The submodule flag supplies every integer from dim V_0 to dim N−1 because V_0+NJ misses exactly one top coordinate of N. The n−1 generating projectives for V_0 retain the n−2 independent internal seam relations, so dim V_0≤L_(n−1). These two ranges are consecutive and cover [L_(n−1),L_n]. For n=1, the nonzero quotients in a composition series of P have simple top and are indecomposable, giving dimensions 1,…,d. Since L_n tends to infinity, every positive dimension is obtained.

## 5. Split-field and transport scope

No step requires algebraic closedness. Split basicness is used for the residue fields of the corner rings, the one-dimensional simple modules, scalar top coordinates, and the semisimple complement spanned by the primitive idempotents. Fitting, Nakayama, the nilpotent-kernel argument, and the single Jordan-block computation work over arbitrary fields. The scalar-plus-nilpotent proofs avoid the algebraically closed eigenvalue formulation appearing in the older source.

Infinity of k is needed only for the assertion that infinitely many different λ occur at one fixed value of n. Over a finite field, the construction still gives indecomposables in every dimension and the exact faithful representation embedding; the candidate does not claim infinitely many modules of a fixed finite dimension in that case.

Inflation along A→B is fully faithful and exact. It preserves underlying vector spaces, endomorphism rings, indecomposability, and isomorphism classes. It also preserves composition length because the simple B-modules are the corresponding simple A-modules. Morita equivalence preserves the ideal lattice, simple objects, and composition length. Thus the nonbasic conclusion follows exactly with lengths, and no unsupported equality with original vector-space dimension is needed.

## 6. The precise distributive obstruction

The final qualification “split basic” is necessary and sufficient for the stated elementary argument. If x lies in an e–f corner annihilated by J on both sides, then for every a,b in the algebra,

```text
a x b = λ_e(a) λ_f(b) x,
```

where λ_e,λ_f are its scalar residue coordinates. Thus every vector subspace of that corner is a two-sided ideal. Given independent v,w, the three distinct lines kv, kw, k(v+w) violate distributivity: kv∩(kw+k(v+w))=kv, while its two separate intersections are zero. This remains true over the field with two elements.

The ideals of a quotient correspond to an interval in the original ideal lattice. A quotient of a distributive algebra is therefore distributive and cannot acquire the required pair in the split basic setting. For a split nonbasic algebra this boundary is transported through a basic Morita representative, as the revised candidate says. Literally claiming that every primitive socle-corner subspace is an ideal in an arbitrary nonbasic algebra would be false, for example in M_2(k); that overbroad wording has been removed.

This obstruction proves only that the present two-socle mechanism does not apply to the remaining distributive case or its quotients. It does not rule out a different construction there.

## 7. Source and dependency audit

I checked the following actual proof passages:

- Bongartz, *Indecomposables live in all smaller lengths*, arXiv:0904.4609v2, `references/items/arxiv/0904.4609v2/source/arxiv-source.tex`: conventions at lines 91–95; nilpotence lemma at lines 99–107; nondistributive reduction at line 110; construction, lemma `nondis`, and its proof at lines 112–159. The source works with left modules; the candidate's right-module reversal is consistent. Its §1 proof uses the same two flags. The candidate makes the required first quotient step explicit and replaces the source's eigenvalue language by field-independent arguments.
- Bongartz, *Representation embeddings and the second Brauer-Thrall conjecture*, arXiv:1611.02017v5, `references/items/arxiv/1611.02017v5/source/arxiv-source.tex`: elementary embedding into the bipartite quiver at lines 152–162; the socle-ideal construction and Theorem 1 at lines 192–267, especially the projective-cover/morphism argument at lines 226–244 and affine bimodule calculation at lines 254–263; nondistributive corollary at lines 282–299.

The first source cites a distributive-algebra characterization before its reduction. The second source mentions the Jans/Kupisch characterizations before its corollary. The candidate does not import either characterization: its tensor-corner radical filtration and product-of-chains argument prove the direction it needs, and its explicit ideal saturation proves survival in the quotient.

The embedding proof branch uses only finite-dimensional module maps, projective covers, radical maps, and the elementary Kronecker input; the candidate reconstructs its two-generator case directly by recovering T on the top. The consecutive-length proof branch uses the explicit seams, flags, and Fitting arguments. Neither branch calls the main no-gap theorem, BT II, multiplicative bases, standardness, ray categories, or covering theory. No later branch of either paper is needed for the candidate.

This was a bounded audit of those constructions and their actual local dependencies, not a proof audit of the entire cited papers. Elementary finite-dimensional algebra, including Nakayama, Fitting, composition series, ideal correspondence, and Morita theory, remains the foundational input. The resulting proof package is correctly presented as a reconstruction of known statements. There is no unresolved dependency on either full no-gap or full BT II.
