# Nonsplit covering transport and coefficient ray structure

Date: 2026-10-12T15:22:07+09:00
Agent: OpenAI gpt-6-astra in pi
Status: proved/agent for the theorems below; constructing-agent work, not independently audited or owner-checked. No novelty claim.

## Scope and outcome

The owner explicitly authorized an attack on extending Bongartz's distributive minimal-infinite ray/covering method, with other routes allowed. The question remains no-gap for composition lengths over perfect, possibly nonsplit fields. There is no manuscript authority.

This note establishes:

- torsion-free Galois-cover pushdown preserves indecomposability, residue endomorphism division algebras, composition length, and almost split sequences over every field;
- the entire finite-convex-representation-finite branch of Bongartz's final argument consequently extends to nonsplit coefficients;
- in the rank-one-arrow, uniserial-corner sector, the local corner rings are truncated skew-polynomial rings, the other corners are one-sided cyclic, and the algebra becomes distributive after splitting and basic reduction;
- if coefficient-bimodule types do not repeat, those corners give a genuine multiplicative ray decomposition, with automorphism and cocycle coefficients retained;
- for uniform central-division residue coefficients, the algebra is a tensor product with a split algebra, so classical minimal-infinite ray standardness and the free universal cover transfer;
- unbounded admissible reduced walks in a monomial species with invertible arrow bimodules give indecomposables of every positive length by explicit string-like modules and pushdown.

These results do not produce a suitable standard ray cover for every remaining algebra. In particular the nontrivial-center/valued-arrow case, the repeated-type reconstruction problem, and the infinite finite-convex-subcategory branch are not resolved.

## 1. Covering conventions

Let C be a small basic locally bounded k-category: distinct objects are nonisomorphic, endomorphism rings are local, and for each object x the sums of the k-dimensions of C(x,y) and C(y,x) are finite. Its finite-dimensional left modules are covariant k-linear functors to finite-dimensional k-spaces with finite total dimension. They form a Hom-finite Krull–Schmidt length category with finite-dimensional projectives and injectives.

Let a torsion-free group G act by k-linear automorphisms, freely on objects. Assume there are finitely many object orbits and the orbit category A=C/G is a basic finite-dimensional algebra/category. We use the actual orbit covering F:C→A, with its usual direct-sum Hom isomorphisms, not merely a functor called a cover because it maps quivers onto one another. Write F_λ for pushdown.

It is exact, and for finite-dimensional M,N there are natural isomorphisms

    Hom_A(F_λM,F_λN) ≅ ⊕_{g∈G} Hom_C(M,gN).

The multiplication is the translated convolution multiplication. Only finitely many terms can be nonzero: a nonzero map requires an intersection of the finite supports, and the object action is free. Translating the displayed convention, if necessary, gives the equivalent formula with gM in the first argument.

Each simple at x pushes to a simple at Fx with the same residue division ring. Explicitly its only nonzero orbit component is the regular simple over C(x,x)/rad C(x,x); other homogeneous morphisms and radical endomorphisms act by zero. The degree-zero endomorphisms already act as the entire division ring, so it is simple. Exactness therefore gives

    length_A(F_λM)=length_C(M).

This is a composition-length statement, not a scalar-extension dimension comparison. Vertex division rings may be noncommutative, have nontrivial centers, and be carried to one another by nontrivial k-automorphisms.

## 2. Indecomposability and the residue division ring

**Theorem 1.** Under Section 1, for every finite-dimensional indecomposable M,

    F_λM is indecomposable,
    End_A(F_λM)/rad ≅ End_C(M)/rad.

Moreover F_λM≅F_λN for indecomposable M,N exactly when N≅gM for some g∈G.

First, no nonidentity g can satisfy gM≅M. Otherwise g permutes the finite nonempty support of M; a positive power fixes an object, contrary to object freeness and torsion-freeness.

Put E=End_C(M) and Δ=E/rad E. On

    R=End_A(F_λM)=⊕_g Hom_C(M,gM)

define π:R→Δ by taking the identity-degree component modulo rad E. This is a ring homomorphism. A contribution to identity degree from two nonidentity degrees factors through a translate gM not isomorphic to M. Such a composite is noninvertible in E: invertibility would make M a summand of the indecomposable gM, forcing an isomorphism. Thus these contributions lie in rad E. Surjectivity is immediate.

The kernel consists of radical identity-degree maps and all nonidentity-degree maps. Every homogeneous factor in a product from this kernel is a nonisomorphism between translates of M. All translates have the same length L. The Harada–Sai lemma makes every sufficiently long such composite zero; the uniform bound 2^L suffices. Consequently

    (ker π)^(2^L)=0.

Harada–Sai applies to this length category directly. Alternatively, any finite chain under consideration is supported on a finite union of objects and may be regarded as a chain of modules over the finite-dimensional quotient category killing all other objects. Hom spaces and lengths of these modules are unchanged. The bound depends only on L, not on that finite quotient.

Thus ker π is nilpotent and R/ker π=Δ is division. This proves locality and the asserted residue-ring isomorphism.

For the orbit assertion, suppose F_λM≅F_λN. Expanding an isomorphism and its inverse into homogeneous components expresses 1_M as a finite sum of composites through translates of N. If none is isomorphic to M, every summand lies in rad End_C(M), an impossibility. The converse follows from the definition of pushdown.

This is the classical covering mechanism with division rings retained; it does not depend on a common scalar eigenvalue.

## 3. Almost split transport and the unboundedness step

Finite-dimensional C-modules have almost split sequences. One way to see the usual AR framework here is that finite-dimensional modules on either side are finitely presented, projectives and injectives are finite-dimensional, and k-duality preserves these module categories. The standard dualizing-category proof applies without a splitting hypothesis.

Pushdown sends finite projectives and injectives to the corresponding projectives and injectives downstairs. It preserves radical maps between indecomposable projectives: a pushdown of a radical map could be invertible only if its source and target were translates; in that case Section 2 identifies that homogeneous nonisomorphism as radical. Thus minimal projective presentations remain minimal. The natural compatibility with duals of representables then gives

    F_λ(τ_C M) ≅ τ_A(F_λM)

for nonprojective M. Nonprojectivity is preserved as well, since a minimal projective cover becomes an isomorphism only if its kernel, and therefore the original kernel, is zero. Dually the same holds for τ⁻ and noninjectivity.

The covering Hom formulas applied to projective resolutions give

    Ext¹_A(F_λM,F_λN) ≅ ⊕_g Ext¹_C(M,gN).

In particular a nonsplit extension in identity degree stays nonsplit.

Now let ξ be the almost split class in Ext¹_C(M,τ_C M). Its pushdown is annihilated, under pullback, by rad End_A(F_λM). For an identity-degree radical map this is the usual almost split property. A nonidentity-degree contribution is, after translation, pullback of an almost split extension along a nonisomorphism between indecomposable translates, and is again zero. Section 2 describes the whole radical this way.

By AR duality, the socle of Ext¹_A(X,τ_A X), as a right End_A(X)-module, is one-dimensional over the corresponding residue division ring; its nonzero elements are the almost split classes. Applying this with X=F_λM proves that F_λξ is almost split. No assertion that all A-modules lift is needed.

For projective and injective boundary vertices, use exactness and the preservation of simples in rad P→P and I→I/soc I. Consequently the indecomposables in the image of F_λ form a nonempty union of AR components.

**Corollary 2.** If A is connected and representation-infinite, the finite-dimensional indecomposables of C have unbounded composition lengths.

Otherwise their images have a common length bound, and any AR component in the image is bounded. The bounded-component theorem for connected Artin algebras then makes A representation-finite, a contradiction. The Artin-algebra scope of that theorem is explicitly checked in Reiten, Theorem 2.1.6; see Section 9.

## 4. The finite-convex branch of no-gap

**Theorem 3.** Assume the setup of Section 1, with A connected and representation-infinite. Suppose every finite set of objects of C is contained in a finite full convex subcategory, and every such finite convex subcategory is representation-finite. Then A has indecomposables of every positive composition length.

Fix n. By Corollary 2 choose an indecomposable M upstairs of length at least n. Enclose its support in a finite convex B. Its restriction to B is indecomposable. The arbitrary-field representation-finite theorem recorded in multiplicative-basis-conceptual-proof:48 gives a B-module of length n. Convex extension by zero preserves its endomorphism ring and length, and Theorem 1 pushes it to an indecomposable A-module of length n.

More generally, the same conclusion follows whenever these finite convex pieces each have no gaps and the finite-convex exhaustion exists. The representation-finite case is the presently verified uniformly applicable terminal case. The theorem does not supply the cover or show that its infinite-type finite convex pieces have suitable quotients.

This removes an entire field-sensitive concern from Bongartz's final argument: after a torsion-free cover with locally finite-type convex pieces is constructed, neither scalar division rings nor density of pushdown are additional obstacles.

## 5. Rank-one arrows restore one-sided uniserial corners

Let k be perfect and A basic finite-dimensional. Choose a Wedderburn–Malcev complement

    S=∏_i D_i ⊂ A,     J=rad A,
    R_i=e_iAe_i,       M_ij=e_iAe_j.

Assume:

- every M_ij is uniserial as an (R_i,R_j)-bimodule;
- every nonzero arrow block e_i(J/J²)e_j is invertible as a D_i–D_j-bimodule, equivalently it has rank one on both sides.

A zero arrow block is allowed. Invertibility includes a k-algebra isomorphism between the endpoint division algebras; connected components therefore have mutually isomorphic D_i.

### 5.1 All coefficient constituents are invertible

Since S is separable, S⊗_k S^op is semisimple. Choose an S-bimodule section of J→J/J². It gives a surjection from the tensor algebra of the arrow bimodules onto A. Every composable tensor product of the given invertible bimodules is again invertible and simple as an endpoint bimodule. The layers J^n/J^{n+1}, and hence all simple S-bimodule constituents of A, are therefore invertible.

### 5.2 Each local corner is a truncated skew-polynomial ring

Let K_i=rad R_i. Uniseriality of R_i as a bimodule implies that K_i/K_i², if nonzero, is simple as a D_i-bimodule. By 5.1 it is invertible, hence one-dimensional on both sides. Nakayama gives a common left and right radical generator and makes R_i a chain ring.

There is a sharper coefficient statement. Separability gives a D_i-bimodule section of K_i→K_i/K_i². Choose a left generator t_i of its image. There is a k-automorphism σ_i of D_i such that

    t_i d=σ_i(d)t_i.

The corner is generated by D_i and t_i. If h_i is its Loewy length, all its nonzero radical layers have left D_i-dimension one, so dimension comparison gives

    R_i ≅ D_i[t_i;σ_i]/(t_i^(h_i)).

For a division corner h_i=1, with t_i omitted. This is a skew-polynomial presentation, not a claim that σ_i is inner.

### 5.3 Each off-diagonal corner is cyclic on one side

The two subbimodules K_iM_ij and M_ijK_j are comparable. Separability gives

    rad(R_i⊗R_j^op) M_ij = K_iM_ij+M_ijK_j.

Its quotient is a single invertible D_i–D_j-bimodule. If K_iM_ij contains the other summand, M_ij/K_iM_ij has left D_i-rank one. Nakayama makes M_ij cyclic as a left R_i-module. In the opposite case it is cyclic as a right R_j-module. Because R_i and R_j are chain rings, the cyclic module is uniserial on that side.

Thus the one-sided cyclicity used in the classical distributive ray setup is recovered in this rank-one sector. Bimodule uniseriality alone, without the rank-one restriction on coefficient constituents, would not justify this conclusion.

### 5.4 Distributivity survives splitting in this sector

**Theorem 4.** Under the hypotheses of Section 5, a basic algebra Morita equivalent to A over an algebraic closure is distributive.

After splitting D_i and applying basic Morita reduction, the skew corner in 5.2 is a product of truncated oriented-cycle Nakayama algebras: σ_i permutes the central-embedding vertices, its invertible arrow bimodule gives one arrow at each such vertex, and t_i^(h_i)=0 gives the truncation. This description also includes one-vertex truncated polynomial factors. In particular all indecomposable projectives of the split corner are uniserial.

Suppose M_ij is left cyclic. Its left top is an invertible D_i–D_j-bimodule. After scalar extension, multiplying on the right by a primitive idempotent f in the split D_j makes that top a single simple module over the split D_i. Thus (K⊗M_ij)f has simple top over K⊗R_i and is a quotient of an indecomposable uniserial projective. It is uniserial. Restricting further to a primitive target idempotent e gives a cyclic uniserial module over e(K⊗R_i)e: explicitly one retains the successive visits to e along the truncated Nakayama path, with the local cycle acting by the next visit. The right-cyclic case is dual.

Hence each new primitive corner is cyclic on one endpoint side, and each new endomorphism corner is uniserial. This is precisely the split distributivity criterion.

The quaternionic H–R example does not contradict this theorem: its arrow has valuation (1,4), not (1,1). Among the remaining perfect-field candidates, geometric nondistributivity is therefore no longer an obstruction when all arrow valuations are (1,1). Geometric minimality, however, has not been established in general.

## 6. A coefficient ray form when types do not repeat

Continue with Section 5 and impose the additional condition that each e_iAe_j is multiplicity-free as a D_i–D_j-bimodule. This condition refers to the semisimple coefficient action, not to the endpoint radical filtration.

The S-bimodule decomposition

    A=⊕_p L_p

into its simple isotypic components is then canonical for the chosen S. Each L_p is invertible. A multiplication map

    L_p⊗_{D_j}L_q → A

has simple domain. It is either zero or an isomorphism onto one unique L_r. Thus multiplication has no additive mixing between coefficient lines.

The lines, with zero products adjoined, form a ray category P. To check the less formal axioms: local endomorphism lines are the successive powers of t_i; the other corners are cyclic under one endpoint by 5.3; cancellation follows because invertible bimodule types cancel and a type occurs at most once in each corner. These lines agree with the unit-orbit strata of the one-sided uniserial corners. The usual radical-drop ambiguity in ray multiplication cannot occur: an intervening radical coefficient has a nonidentity D_j-bimodule type, since the identity type already occurs in D_j and multiplicities are one. Tensoring on either side by invertible types cannot turn it into the type of L_p⊗L_q.

Choose a generator x_p of each line. It records a k-isomorphism σ_p:D_source→D_target, and for a nonzero product choose c(p,q)∈D_target^× such that

    x_p d=σ_p(d)x_p,
    x_p x_q=c(p,q)x_(pq).

Associativity gives, whenever the products are nonzero,

    σ_p σ_q=Ad(c(p,q)) σ_(pq),
    c(p,q)c(pq,r)=σ_p(c(q,r))c(p,qr).

This is an explicit modulated, twisted ray presentation of A. Both automorphisms and cocycle coefficients are retained. It is NOT a proof that all c(p,q) can be normalized to one, nor a proof of the general minimal-infinite standardness theorem.

The limitation is exact: if a coefficient-bimodule type repeats, products and changes of lifts can mix its copies. Semisimplicity of S⊗S^op no longer selects a canonical line decomposition. This is the reconstruction problem left to a crown/contour or deformation argument. In particular, the multiplicity-free hypothesis is quite restrictive in the ordinary scalar case, where it forces Schurian corners.

## 7. Uniform central division coefficients: an actual standardness theorem

**Theorem 5.** Let A be basic finite-dimensional over a field k, with

    A/J ≅ D^n

for one finite-dimensional central division k-algebra D. Then A≅D⊗_k B for a split basic k-algebra B. Ideals of A correspond to ideals of B, and finite representation type is equivalent for A and B. If A is distributive and minimal representation-infinite, then

    A ≅ D⊗_k kP

for a minimal representation-infinite scalar ray category P with interval-finite universal cover and free fundamental group. In particular D⊗k k(P̃)→A is a coefficient-preserving torsion-free cover to which Sections 1–4 apply.

Because D^n is separable, choose a semisimple complement and embed D diagonally in it. Set B=C_A(D), the centralizer of this diagonal copy. The elementary central-simple double-centralizer argument gives A≅D⊗B: as a module over D⊗D^op≅End_k(D), A is a sum of copies of the regular D-bimodule, and the multiplicity space is its D-centralizer. Multiplication identifies the tensor-product algebra structure. Taking quotients by the radical shows B/rad B≅k^n.

The same matrix-algebra argument identifies every two-sided ideal of A with D⊗I for an ideal I of B. Hence ideal-lattice distributivity transfers. Choose a finite separable splitting field K for D. Then A_K≅M_s(B_K). Finite representation type is preserved and reflected by finite separable extension: restriction and induction, with the separability splitting for modules over the extended algebra, bound both indecomposable lists by summands of finitely many induced or restricted modules. Thus A is representation-finite exactly when B is, and this applies to every corresponding quotient. Minimal representation-infinity transfers as well.

Bongartz's split minimal-infinite theorem now supplies B≅kP, the interval-finite universal cover, and the free fundamental group. Tensoring that cover with D does not change its objects, deck group, or path intervals; it retains the division coefficients rather than extending scalars to a splitting field.

For a remaining minimal perfect-field counterexample whose simple residue division rings all have center k, Theorem 5 automatically applies. Indeed the previous reduction leaves only valuation pairs (1,1), (1,2), (2,1), (1,3), (3,1). If both endpoint division algebras are central over k, their k-dimensions are squares, whereas the ratios 2,3,1/2,1/3 are not rational squares. Thus every nonzero nonloop arrow must have valuation (1,1), identifying the endpoint division algebras. Connectedness gives a common D.

This settles standardness and cover existence in that central-coefficient sector. It does not by itself finish no-gap there: if an infinite-type finite convex piece appears, the classical argument leads to a division-coefficient tame-concealed problem. Tensoring arbitrary indecomposables with D is not automatically indecomposability-preserving. A sufficient terminal input would be absolutely indecomposable scalar tame-concealed modules in every required length, or a direct division-coefficient shortening theorem. Neither terminal input is claimed proved in this note.

## 8. Actual consecutive lengths from monomial coefficient covers

Let A be a finite-dimensional monomial species algebra over any field. Precisely, it is a tensor algebra of a finite quiver species, each specified arrow bimodule is invertible, and its admissible ideal is generated by whole path bimodules. Multiple specified arrows are allowed. This is a presentation hypothesis, not a consequence of general distributivity.

Call a reduced walk admissible if it has no immediate reversal and contains neither a forbidden oriented path nor the inverse of such a path. If there are admissible reduced walks of arbitrarily large length, A has indecomposables of every positive composition length.

Lift the species and its monomial zero relations to the universal graph cover. This is a tree with a free deck group; the lifted category is locally bounded because the admissible ideal imposes a uniform bound on nonzero oriented path lengths. Its orbit algebra is A.

A reduced walk lifts to a simple path in that tree. For any n choose a segment with n vertices. Put a rank-one module over the vertex division algebra at each of those vertices, and zero elsewhere. Along its edges use the isomorphisms supplied by the invertible arrow bimodules. Equivalently, identify division coefficients successively along the tree path so that all its nonzero edge maps are identities. All monomial relations hold by admissibility.

An endomorphism is determined by its value at one vertex, since the invertible edge maps transport it uniquely along the path. Its endomorphism algebra is that vertex division algebra, up to the usual opposite convention. The module is indecomposable and has length n. Theorem 1 pushes it down without changing length or indecomposability.

In particular any reduced cyclic word all of whose powers are admissible supplies every length by truncating its unwrapped lift. There is no need for a single Kronecker pair, and coefficient twisting around the original cycle does not obstruct this construction. No classification of all modules as strings and bands is used or claimed, and representation-infinity alone is not claimed to force this walk criterion for arbitrary monomial species.

## 9. Literature, evidence, and the precise remaining obstruction

The method is an extension/assembly of classical covering arguments, not a novelty assertion.

- Bongartz, *Indecomposables live in all smaller lengths*, arXiv:0904.4609v2: the split-field scope is stated at source line 91; the standardness/free-cover theorem and final convex-piece argument are at lines 1882–1927 of `references/items/arxiv/0904.4609v2/source/arxiv-source.tex`. The coefficient construction in Section 7 uses this theorem, not a claim that general scalar-extension descent preserves distributivity or minimality.
- Gabriel, *The universal cover of a representation-finite algebra*, LNM 903 (1981), 68–105, is the classical source for the covering/AR mechanism. As a scope check, Paquette–Prasad–Wehlau, arXiv:2410.21592v1, source lines 338–388 and 575–586, recalls exact pushdown, orbit Hom spaces, torsion-free indecomposability preservation and τ-compatibility, but assumes an algebraically closed field. Those statements were not silently cited as already proving the nonsplit scope: Sections 1–3 give the division-ring argument.
- Harada–Sai: Assem–Simson–Skowroński, *Elements of the Representation Theory of Associative Algebras I*, IV.5.2, printed pp.139–140 / PDF pp.150–151. The proof is an induction using images, kernels, lengths and indecomposability, so it works in the nonsplit length categories used here. The quantitative bound and that proof were visually checked at `references/derived/pages/elements-of-the-representation-theory-of-associative-algebras-I_p151.png`; the existing extraction is `references/derived/text/assem-simson-skowronski-elements-I.txt`.
- Reiten, *The use of almost split sequences in the representation theory of artin algebras*, Theorem 2.1.6, printed p.43 / PDF p.15: a bounded AR component of a connected Artin algebra forces finite representation type. The arbitrary-Artin-algebra scope was checked in the text and visually at `references/derived/pages/the-use-of-almost-split-sequences-in-the-representation-theory-o_p15.png`.
- The coefficient corner and normalization arguments use Wedderburn–Malcev, separability of the vertex division algebras over a perfect field, and central-simple double centralizers. The finite-type no-gap input is the earlier constructing-agent theorem, not a new independent audit.

The remaining work is now more sharply divided:

1. In the rank-one sector, geometric distributivity is proved, but geometric minimality is not automatic. A quotient upstairs need not descend. A Galois-stable-quotient condition cannot be substituted for the ordinary minimality hypothesis in Bongartz's crown theorem without proof.
2. Repeated coefficient types allow additive mixing. Section 6 eliminates it only under the stated multiplicity-free condition. Its cocycle coefficients have not been normalized in general.
3. Genuine valuations (1,2) and (1,3), and their reverses, lie outside the invertible-arrow corner argument. They need a valued replacement, not suppression of the modulation.
4. Even after cover existence, the infinite-type finite-convex-piece branch needs a nonsplit separation/tame-concealed argument. Section 4 already completes the other branch.
5. No universal one-pair detector or automatic large indefinite extension layer is inferred.

No QPA computation, data output, manuscript edit, or independent audit was performed.

## Canonical implications

- Record the nonsplit torsion-free covering/AR transport theorem and the finite-convex no-gap criterion.
- Record the rank-one corner/geometric-distributivity structure, with its stronger multiplicity-free coefficient ray form kept explicitly conditional on that extra hypothesis.
- Record standardness and free cover existence for distributive minimal-infinite algebras with uniform central division coefficients.
- Record the monomial admissible-walk sufficient criterion for all positive lengths.
- Update the active route from a prospective covering program to these verified-at-agent-level components. Preserve the general perfect-field no-gap target as open and the earlier theory at its stated evidence level.
