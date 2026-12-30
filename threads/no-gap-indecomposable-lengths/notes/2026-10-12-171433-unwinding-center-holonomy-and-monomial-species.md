# Unwinding center holonomy and no-gap for monomial species

Date: 2026-10-12T17:14:33+09:00
Agent: OpenAI gpt-6-astra in pi
Status: proved/agent; constructing-agent work, not independently audited or owner-checked. No novelty claim.

## Outcome

The owner authorized continuation after the central-division theorem. This note attacks genuine twisting of vertex centers rather than replacing it by a constant tensor factor.

The main conclusions, over **every field**, are:

1. A torsion-free Galois cover whose vertex division rings are central over one compatible coefficient field implies no-gap downstairs. There is no interval-finiteness or finite-convex-exhaustion requirement.
2. For a bound species with invertible specified arrow bimodules, the center action along walks defines a center-holonomy representation of a suitably chosen presentation group. If it factors through a torsion-free quotient of that group, the cover in (1) exists and no-gap follows.
3. In particular, **every finite-dimensional monomial species algebra with invertible specified arrow bimodules satisfies no-gap**. Representation-infinite examples have every positive composition length. The earlier requirement of arbitrarily long admissible reduced walks is removed.
4. The method also covers nonmonomial coefficient local systems on finite posets with torsion-free fundamental group. A complex-conjugation twist over a triangulated torus gives a genuinely nonsplit, representation-infinite real-algebra example outside the preceding constant-coefficient theorem.

The general perfect-field target remains open. We do not prove that every remaining minimal-infinite algebra has an appropriate torsion-free presentation. Noninvertible small-valued arrows are outside this construction.

Modules are finite-dimensional left modules and length means composition length. All division algebras and arrow bimodules are finite-dimensional over the indicated ground field. A specified arrow bimodule is called invertible here when it has rank one on both endpoint sides; in particular it identifies the two endpoint division algebras as k-algebras.

## 1. A cover with a common central coefficient field is enough

**Theorem 1.** Let C→A=C/G satisfy the covering hypotheses of catalog Claim 15: C is basic locally bounded over k with finite-dimensional representables and corepresentables; G is torsion-free and acts k-linearly and freely on objects; there are finitely many object orbits and A is a connected basic finite-dimensional orbit algebra.

Suppose that for a finite field extension L/k, C has an L-linear structure extending its k-linear structure, and that the center of every vertex residue division algebra is exactly the image of L. The G-action need not be L-linear. Then A satisfies no-gap. If A is representation-infinite, it has every positive indecomposable composition length.

The finite-type assertion is the previously established arbitrary-field finite-type theorem. Assume A is representation-infinite. The covering/AR transport theorem implies that indecomposable lengths upstairs are unbounded.

Fix n and choose an indecomposable C-module M of length at least n. Let E be its finite support. Form the finite-object quotient category

    B_E = C / (all objects outside E),

retaining only the objects of E. Concretely, its morphism space between x,y∈E is C(x,y) modulo maps factoring through finite sums of objects outside E. Its category algebra is finite-dimensional over L. The vertex residue division rings are unchanged: a composite through a distinct object lies in the categorical radical, and the resulting ideal at an endomorphism corner is contained in its local radical.

M is naturally a B_E-module, since every factorization through an object on which it vanishes acts by zero. Its endomorphism ring, indecomposability, and length are unchanged. Every simple B_E-module has endomorphism division ring central over L. The central-vertex no-gap theorem, catalog Claim 23, therefore produces a B_E-module of length n that is indecomposable. Inflation to C and Galois pushdown to A preserve length and indecomposability.

This proves the theorem. The L-vector-space structures on the values of a C-module are supplied by its central L-action, so there is no change of module category or of composition length when this proof treats C and B_E as L-linear.

**Why this strengthens the cover criterion.** E need not be convex. We use a finite-support quotient, not a full subcategory followed by an unjustified extension by zero. Such a quotient is allowed to have finite or infinite representation type: Claim 23 covers both. Consequently interval-finiteness, a convex exhaustion, and separation or preprojective properties of finite pieces are unnecessary once their vertex centers have been made central over a common L.

## 2. Presentations with invertible arrow bimodules

Let Q be a finite connected quiver, let S=∏_i D_i, and put

    T=T_S(⊕_a M_a),       A=T/I,

where every specified M_a is invertible and I is admissible. Thus, writing R for the arrow ideal, R^N⊂I⊂R² for some N. Multiple specified arrows are allowed. This is a presentation assumption, not a claim that every algebra over an imperfect field has a coefficient-algebra splitting.

Choose a left generator u_a of each arrow bimodule. For a:s→t it gives an isomorphism φ_a:D_s→D_t with

    u_a d = φ_a(d)u_a.

For a path p, multiplication of the generators gives u_p and the composite isomorphism φ_p. A relation in the corner from i to j can be written

    r = Σ_p d_p u_p,       d_p∈D_j,

with finitely many paths p:i→j and with zero coefficients omitted. The coefficients are placed on the left; each nonzero one is invertible.

Transport along a spanning tree identifies all D_i with one division k-algebra D. Write L=Z(D). The induced center maps of the tree arrows can be made identities; the other arrows give automorphisms of L over k. Their generated subgroup H⊂Aut_k(L) is finite. Nothing requires these automorphisms to be inner on D or trivial on L.

### 2.1 Center-homogeneous relations can be chosen

Say that r is center-homogeneous when all paths occurring in r induce the same map on endpoint centers. We can choose a finite generating set of I consisting of such relations, without assuming k or L/k perfect.

In the spanning-tree coordinates above, paths are partitioned by their induced σ∈H. The extension L/L^H is finite Galois. Choose ℓ∈L for which the values σ(ℓ), σ∈H, are pairwise distinct. On a fixed path-space corner, right multiplication by ℓ acts on the σ-part as left multiplication by the central scalar σ(ℓ). The spectral projection onto that part is

    Π_σ = ∏_{τ≠σ} (R_ℓ − L_{τ(ℓ)}) / (σ(ℓ)−τ(ℓ)).

Here R_ℓ and L_c denote right and left multiplication, respectively. These operators preserve I because it is a two-sided ideal. Thus every center-homogeneous component of a relation in I also lies in I. Replace a finite generating set by its finitely many such components. The resulting relations still generate I: they lie in I and their sums recover the old generators. Include the finitely many length-N paths among the monomial generators if desired. This also makes the local boundedness of the covers below explicit.

This separation is only by **center type**. Repeated coefficient-bimodule types and mixing among paths of the same center type are not eliminated or assumed absent.

### 2.2 The presentation group and its center holonomy

Fix a center-homogeneous generating set ℛ. Form the usual walk group π(Q,ℛ), at a base vertex, by allowing formal inverse arrows, cancelling inverse pairs, and identifying paths that occur together in one relation of ℛ. A monomial relation imposes no path identification. Equivalently, attach a two-cell for each such path equality to the underlying graph.

This group is presentation-dependent; no claim of invariance under changing generators is needed. We impose these identifications for the specified generating relations, whether or not they are a minimal set.

Transport on the centers is unchanged by each identification. It therefore defines a homomorphism

    ρ : π(Q,ℛ) → Aut_k(L).

We call ρ the center holonomy: it records the automorphism induced on the center after transport around a closed walk. The construction is independent of the inner ambiguity in choosing arrow generators. Changing spanning-tree identifications merely changes its coordinates.

## 3. A torsion-free factor of center holonomy gives no-gap

**Theorem 2.** In Section 2, suppose there is a surjective homomorphism π(Q,ℛ)→Γ to a torsion-free group such that ρ factors through Γ. Then A satisfies no-gap, over every field k. If A is representation-infinite, every positive composition length occurs.

In particular the conclusion holds whenever π(Q,ℛ) itself is torsion-free.

### 3.1 Build the coefficient cover

Take the connected quiver cover corresponding to ker(π→Γ). Lift the actual D_i, arrow bimodules M_a, and relation coefficients d_p to their occurrences upstairs. Every relation lifts with a common source and target because its paths have the same degree in Γ. This is the ordinary group-graded covering construction, with division-ring coefficients left in place.

More explicitly, choose base walks to the vertices and assign to each arrow its resulting degree in Γ. Relations are homogeneous for these degrees. The category with vertices (i,g), g∈Γ, and the corresponding lifted homogeneous morphism spaces is a Galois cover C with deck group Γ and orbit A. Its orbit Hom spaces are the original morphism spaces, decomposed by degree. All positive paths of length N vanish upstairs. Thus C is locally bounded with finite-dimensional representables and corepresentables; its vertex residue rings are the original D_i and it is basic. The action is k-linear and free on objects.

### 3.2 Make the center central upstairs

Choose a lift of the base vertex. Transport L along any walk to a vertex x upstairs, obtaining an identification

    ι_x:L→Z(D_x).

This identification is independent of the walk: the difference between two walks maps to ker(π→Γ), on which ρ is trivial. It is only the center identification that must be independent; the corresponding full division-algebra transports may differ by inner automorphisms.

For every lifted arrow a:x→y,

    u_a ι_x(λ)=ι_y(λ)u_a     for λ∈L.

Hence the family (ι_x(λ)) defines a central scalar action on the whole category, compatible with arbitrary relation coefficients. It makes C L-linear, and every vertex residue division ring is central over this L. Deck transformations may act nontrivially on L, which is expressly allowed in Theorem 1.

Theorem 1 now proves no-gap. No coefficient cocycle is normalized and no multiplicity-free hypothesis is used.

### 3.3 Why finite-order center automorphisms do not prevent this

The image of ρ is finite, but Γ need not be. For instance a loop with a center automorphism of order d can be unwound by a Z-cover, with Z→C_d. It is the deck group, not the image acting on the center, that must be torsion-free for the current indecomposability-transport theorem.

There is nevertheless a precise obstruction to this method: a finite-order element of π acting nontrivially on L cannot survive in a torsion-free quotient through which ρ factors. Killing all visible torsion is not asserted to be sufficient to produce the required quotient. Nor is torsion in one chosen presentation asserted to obstruct every alternative presentation or every different proof of no-gap.

## 4. All monomial species with invertible arrows

**Corollary 3.** Every finite-dimensional monomial species algebra with invertible specified arrow bimodules satisfies no-gap over every field. If representation-infinite, it has an indecomposable of every positive composition length.

Here monomial means that I is generated by entire path bimodules. Choose their path generators as ℛ. There are no path identifications, so π(Q,ℛ) is the free fundamental group of the underlying graph. Theorem 2 applies.

One can also see the central coefficient field directly. The universal graph cover is a tree; transport from a chosen vertex identifies the centers consistently along its unique reduced walks. In fact full division coefficients can be identified along this tree, though the stronger normalization is unnecessary.

This result is not merely the earlier admissible-walk construction in different language. A finite tree quiver has a bound on reduced-walk lengths and can nevertheless be representation-infinite because of its branching. Likewise an infinite cover may contain a finite-support quotient of infinite representation type. The present argument handles both possibilities through the central-vertex theorem, without classifying all modules as strings or bands or requiring arbitrarily long admissible walks.

For disconnected Q, apply the proof to a representation-infinite connected component if there is one. If all components are finite type, use arbitrary-field finite-type no-gap.

## 5. A nonmonomial application: coefficient local systems on posets

Let X be a finite connected poset. Suppose its order complex has torsion-free fundamental group. Assign isomorphic finite-dimensional division k-algebras to its vertices, invertible bimodules to its covering relations, and a twisted incidence-category multiplication, with each comparable corner invertible and each composable product nonzero. Assume the multiplication is associative; scalar or division-ring cocycle coefficients are allowed.

The center transports satisfy the triangle relations of the order complex. A Hasse-quiver presentation with the corresponding path-equality relations therefore has its usual group π₁(|X|), and these relations are center-homogeneous. Theorem 2 gives no-gap for the finite-dimensional incidence-type algebra. No triviality of the center local system is assumed.

### A genuine real center twist

Take X to be the face poset of a finite triangulation of a torus. Its order complex is the barycentric subdivision of that torus, so π₁(|X|)≅Z². Put D_x=C at every vertex, regarded over R. Choose the representation

    Z² → Aut_R(C),       (a,b) ↦ conjugation^a.

Using base walks, it gives center transports φ_yx for comparable pairs x≤y, satisfying φ_zx=φ_zy φ_yx. Define the twisted incidence algebra by generators u_yx with

    u_yx c=φ_yx(c)u_yx,       u_zy u_yx=u_zx.

Together with the vertex copies of C and zero products for noncomposable pairs, these formulas define an associative finite-dimensional real algebra A. All specified arrows are invertible and the path relations are center-homogeneous. Theorem 2 applies with Γ=Z².

Every simple has endomorphism ring C, but Z(A)=R. Indeed a central element must be diagonal, and its diagonal complex coefficients are transported consistently along edges; the global possibilities are exactly the invariants of the nontrivial conjugation holonomy. Thus this algebra is not covered by the old central-vertex condition over R, and it is not a constant C-coefficient tensor extension of a split real algebra.

It is representation-infinite. After R→C, the two central embeddings of each vertex coefficient field give the incidence category of the connected double cover determined by the displayed holonomy. This is again a torus face-poset cover. Its one-dimensional local systems, indexed by the characters Z²→C^×, give infinitely many pairwise nonisomorphic indecomposable modules: all structural maps are nonzero and connectedness makes their endomorphism rings C. Finite separable extension preserves and reflects finite representation type, so A is infinite type. Consequently the new theorem gives every positive composition length over R.

This is a theoretical family, not a QPA calculation or a claimed counterexample. The covering result, not scalar-extension preservation of individual lengths, supplies its real composition-length conclusion.

## 6. Remaining obstruction

This continuation removes two prospective requirements from the rank-one route:

- repeated coefficient types do not have to be separated into multiplicative ray lines if a suitable center-homogeneous presentation is available;
- after a torsion-free cover unwinds the centers, one does not need interval-finiteness, separation, or a new nonsplit classification of finite convex pieces.

Over a perfect field, an algebra with invertible arrow blocks has a coefficient-species presentation by Wedderburn–Malcev and the separability of the coefficient bimodule category. Section 2.1 then supplies center-homogeneous relation generators. The unresolved rank-one step is whether the relevant minimal-infinite algebras always admit a choice for which their center holonomy factors through a torsion-free quotient, or can be handled when this fails.

We have not proved that statement. In particular, neither the finite center-unwinding cover by itself nor freeness of the fundamental group of some unrelated scalar minimal-infinite quotient justifies it. A finite cover can have modules with nontrivial deck stabilizers, so the indecomposability argument used here cannot simply be applied to its finite deck group.

The genuine small valuations (1,2), (1,3), and their reverses remain a second, separate obstruction: their endpoint centers need not be isomorphic, and the invertible-arrow transport used throughout this note is unavailable. The general perfect-field no-gap problem remains open.

## Evidence and dependencies

- [Nonsplit covering transport](2026-10-12-152207-nonsplit-covering-transport-and-coefficient-ray-structure.md), Sections 1–3: torsion-free pushdown preserves composition length and indecomposability, and infinite type downstairs forces unbounded lengths upstairs. Its proof is used at the recorded agent status, not independently audited here.
- [Central vertex division coefficients](2026-10-12-163622-absolute-models-and-central-division-no-gap.md), Sections 4–5: no-gap over every field when simple endomorphism division rings are central over the coefficient field. This is the terminal theorem used for finite-support quotients.
- [Arbitrary-field finite type](2026-10-12-132848-finite-type-no-gap-over-arbitrary-fields.md) handles the finite-type cases.
- The group-graded cover, the spectral projections onto center types, and the finite-support quotient argument are supplied explicitly above. The construction retains the classical covering method and does not claim a new source theorem or literature-wide novelty.

No QPA computation, new literature derivative, data output, manuscript edit, or independent audit was performed.

## Canonical implications

- Strengthen the old monomial-walk catalog entry to all monomial species with invertible arrows and the more general torsion-free center-holonomy presentation criterion; do not keep the closed walk-restricted numeric subcase as a duplicate entry.
- Record the independent common-central-field covering criterion, explicitly without convexity or interval-finiteness assumptions.
- Update the remaining rank-one obstruction to the existence of an appropriate torsion-free factor of center holonomy; retain the noninvertible small-valued branch and the general target as unresolved.
