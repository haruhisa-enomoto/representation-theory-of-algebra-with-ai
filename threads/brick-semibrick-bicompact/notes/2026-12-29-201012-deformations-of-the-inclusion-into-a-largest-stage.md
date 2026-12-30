# Deformations of the inclusion into a largest stage

Date: 2026-12-29T20:10:12+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Keep the minimum model B⊂F, labels at its cut, genuine stages in the germ algebra and notation of 2026-12-12-213539. Use also the largest stage S(U) admitting a given label U from 2026-12-15-235429, the equal-class Hom property on 𝒦 as in 2026-12-16-032436, and infinitesimal trace injectivity for bricks in 𝒦 from 2026-12-12-222204. Work over ℂ, with basic B of rank n. An A-label is a B-label admitting the stage A. In the statements below A is sufficiently late that all A-labels lie in 𝒦. This is possible since minimum simple dimension escapes.

**Theorem.** Suppose A=S(U) for some label U.

1. Postcomposition by Aut(A) has an open orbit at the inclusion ι in the variety of unital homomorphisms Hom_alg(B,A). The stabilizer is trivial. Every automorphism of A fixing the A-simple classes extends uniquely to an automorphism of F preserving S(V) for every A-label V, and conversely any homomorphism in that orbit with the original simple restriction vectors has this extension.
2. There is a left exact sequence
```
    0 → Der(A,A) → Der(B,A) → (V*)^n,    V=B/([B,B]+Σᵢ k eᵢ),
```
where eᵢ denote the basal vertex idempotents of B and the final arrow takes traces on the n A-simples. Its i-th component lands in the infinitesimal trace space of the corresponding B-label. Thus the excess in tangent dimension is bounded independently of A.
3. Let R be a finite commutative local ℂ-algebra with residue field ℂ. A unital deformation B→A⊗R of ι arises by restricting an R-algebra automorphism of A⊗R reducing to the identity iff its ordinary traces on the A-simples are unchanged in R. This extension is unique.

One must distinguish the reduced variety in part 1 from the homomorphism scheme in parts 2 and 3.

## Preserving the labels

For now let A be any sufficiently late stage, and let α:B→A be a unital homomorphism for which

    Y^α ≅ Y over B

for every A-label Y, where Y^α denotes restriction along α. Then restriction along α sends t_A into t and f_A into f, by the filtrations into relative simples. The same holds on the opposite side by duality. Fix B-isomorphisms h_Y:Y→Y^α for every A-label Y. They are unique up to scalars, since labels are bricks. The componentwise conjugations

    (g_Y) ↦ (h_Y g_Y h_Y^{-1})

define an automorphism φ of the germ algebra, with φ|B=α. Outside the A-labels arbitrary identity conjugations suffice.

For every stage C, the finite-dimensional subspace

    L = A + A φ(C) A

is a genuine stage. In detail L/A is an A-bimodule. If l:L/A→N is any left A-map with N∈f_A, for fixed a∈A the map c↦l(φ(c)a+A) is B-linear C/B→N^α, hence zero by C/B∈t. This gives l=0, so L/A∈t_A. The right argument gives D(L/A)∈f_A by opposite restriction. Thus L is a B-subbimodule of germs with both signs on L/B. Closure under multiplication follows because the product modulo L factors through (L/B)⊗_B(L/B)=0. This proves the assertion.

Consequently φ restricts to F→F. Its restriction is unique since B→F is a ring epimorphism. For any negative A-label V put C=S(V), so A⊆C. Take a sufficiently long negative Y supporting L, with an inclusion i:V→Y. This map is A-linear by the target sign. Thus i:V^α→Y^α is B-linear. Equip V^α with the C-action transported from V via h_V and equip Y^α with the C-action via φ|C. Then i is C-linear, again by the target sign. Its image in Y is stable under both A and φ(C), hence under L. Thus V admits L and maximality gives φ(C)⊆C, with equality by injectivity and finite dimension. For positive V take a surjection Y→V from a sufficiently long positive Y and apply the source test twice, obtaining stability of the kernel. This proves φ(S(V))=S(V) in both cases. These stages exhaust F so φ on F is an automorphism.

## The orbit

Throughout the rest of the note take A=S(U). A homomorphism β:A→A restricting to ι must be the identity. Indeed β−1 gives a B-linear map A/B→A, zero by the signs. Thus automorphisms extending a fixed α are unique.

For each A-label Y the isomorphism Y^α≅Y holds on an open neighborhood of ι. The ordinary composition class is locally constant by ranks of the basal idempotents. Membership in t is open by strict separation, since a failure is detected by a quotient of one of finitely many nonpositive classes, a closed condition by the proper submodule Grassmannians. Membership in f is open by the analogous submodule condition. For a positive label Y therefore take α with [Y^α]=[Y] and Y^α∈t. There is a nonzero map Y^α→Y by t⊆𝒦 and the oriented equal-class property. It is epic by the positive label test and hence an isomorphism. For negative Y, use Y^α∈f and a map Y→Y^α, automatically monic.

There are at most countably many Y. For each sign at most one such label has a given class, by the same equal-class argument. On each irreducible component through ι, the intersection of these open sets is dense over ℂ. By the preceding construction and S(U)=A each point of the intersection lies in the orbit. The orbit is locally closed and dense in each such component. Removing the other components and taking a neighborhood of ι therefore puts the whole neighborhood inside the orbit. Translation gives openness of the orbit.

An automorphism fixing A-simple classes preserves the cut on all A-modules by the restricted strict separator. Thus its restriction α fixes every A-label up to isomorphism over B, by the preceding equal-class argument, and the constructed extension agrees on A by uniqueness. Conversely an automorphism with unchanged simple restrictions fixes A-simple classes since restriction of classes is a lattice isomorphism. This proves part 1.

## First-order extensions

Suppose d:B→A is a derivation with no change of trace on any A-simple. By additivity all A-labels Y have zero trace of d, viewed as the off-diagonal derivation defining a self-extension over B. By infinitesimal trace injectivity choose H_Y∈Endₖ Y with

    d(b)|Y = [H_Y,b|Y]   for all b∈B.

Since these labels include the whole tail, the H_Y give a germ H and [H,−] is a derivation D on germs extending d. For every stage C containing A, the subspace C+D(C) is a finite B-subbimodule of germs. Indeed D(B)⊆A⊆C and the map induced by D from C/B to (C+D(C))/C is B-bilinear surjective. Thus the two signs hold again, so this is a genuine stage. In particular D restricts to F. The extension to F is unique since a difference vanishes on B and therefore factors on each stage through a left B-map from a torsion module to F.

To see that D(A)⊆A take U negative first. Pick a negative label Y long enough for the action of A+D(A), with an embedding i:U→Y. We may take Y so long that a chosen basis of D(A) acts by the commutators above, by equality of germs. Since i is A-linear,

    H_Y i − i H_U

is B-linear by the commutator identities, hence A-linear by the target sign. Consequently [H_Y,a]i=i[H_U,a] for all a∈A. Thus i(U) is stable under A+D(A), so S(U)=A forces D(A)⊆A. The positive case follows by using an epimorphism p:Y→U, with H_U p−p H_Y now A-linear by the source sign. This proves the required extension.

Conversely for any derivation of A the exponential at a complex parameter is an algebra automorphism. It fixes every simple class by continuity from the identity and the discrete ranks of the primitive idempotents. Hence traces are unchanged and the derivative vanishes on all simple characters. The trace maps on B vanish on commutators by cyclicity and on idempotents by the derivation rule. Injectivity of restriction follows from Hom_B(A/B,A)=0, proving part 2.

## Local Artin bases

Write m for the maximal ideal of R and suppose the traces are unchanged. Starting with p=1, assume the restriction has already been corrected to ι modulo m^p by automorphisms preserving traces. Modulo m^{p+1} its difference from ι is a sum of derivations B→A against a basis of m^p/m^{p+1}. Their traces vanish separately. Extend these derivations to A by part 2. Subtract them by postcomposing with the exponential of the negative sum against lifted basis vectors in m^p. This finite exponential is an automorphism reducing to the identity. It preserves the simple traces, since the trace of every coefficient derivation is zero on all of A. Continuing to m^p=0 proves existence.

Similarly every R-automorphism reducing to the identity is a product of such exponentials, by applying the same induction to automorphisms of A⊗R themselves, without invoking any trace assumption. This proves necessity. A difference of two extensions over the same homomorphism would give, after taking their ratio and its first nonzero order, a nonzero derivation A→A vanishing on B. This is impossible by injectivity in part 2. This proves part 3.

## All ordinary derivations of F are locally finite

The trace test gives a description of the image of restriction

    Der(F,F) → Der(B,F).

It is injective and its image has codimension at most n·dim V. For d:B→F choose any sufficiently late A containing d(B). Then d extends iff all its trace forms on the n A-simples vanish. Every extension preserves every largest stage S(U) containing A. In particular any finite list of derivations and elements of F is contained in a finite-dimensional invariant subalgebra, in the sense that this subalgebra contains the elements and is preserved by the derivations. The Lie algebra Der(F,F) is locally finite as well.

For sufficiency use the germ construction above at A. The proof of D(S(U))⊆S(U) applies with A there replaced by S(U) since d(B)⊆A, with the same commutator realizations on the A-labels. For the case S(U)⊇A, the label U admits A as required. The trace test is independent of A. If C is a larger stage then traces of d on C-simples are obtained from its traces on A-simples by the composition restriction matrix, which is unimodular. This gives a single linear obstruction map from Der(B,F) to (V*)^n, in the original B-coordinates.

For necessity let D:F→F be any derivation, with no local finiteness assumed. For b∈rad B choose l≥1 with b^l=0. Form

    b(t) = Σ_{i=0}^l t^i D^i(b)/i!   in F[t].

The product rule gives b(t)^l≡0 modulo t^{l+1}. Take a finite stage C containing A and all coefficients of b(t). In every C-simple representation the trace of b(t) has zero linear coefficient. Indeed for complex t near zero every eigenvalue has absolute value O(|t|^{(l+1)/l}), by taking l-th powers and bounding the matrix norm. Their sum has this bound, which gives the assertion. Hence the trace of D(b) vanishes there, and also on the A-simples by the preceding lattice argument. The idempotent traces vanish automatically, proving necessity. This proves the extension statement as well as the assertion on finite lists of elements.

Finally fix a finite list of derivations and one largest stage preserved by them all. The Lie algebra they generate acts faithfully on it by uniqueness of extension from B, so is finite dimensional. In particular

    Der(F,F) = lim→ Der(S(U),S(U)),

over cofinal sufficiently late largest stages, using the extension maps defined above. These maps are injective Lie maps by uniqueness. This direct limit assertion concerns derivations, and does not assert that the transition maps on outer derivations are injective.

The analogous statement for automorphisms reads as follows. The group acting trivially on K₀ is the increasing union of the subgroups of automorphisms of sufficiently late largest stages fixing all simple classes, using the extension maps in part 1. Indeed every K₀-trivial automorphism preserves the cofinal largest stages by the twisting argument in [twist rigidity](2026-12-29-201012-endomorphisms-of-the-simple-target-and-projective-classes.md), and its restrictions fix the simple classes by the lattice isomorphism. The image of the full automorphism group in GL_n(ℤ) is finite. Every element has finite order by that same argument. Reduction modulo 3 is injective on any torsion subgroup. For clarity, a nonidentity element in the kernel of finite order would have a nonidentity power of prime order q of the form I+3^a H for a≥1 and H nonzero modulo 3. Expanding its q-th power modulo 3^{a+1} for q≠3, and modulo 3^{a+2} for q=3, gives a contradiction.
