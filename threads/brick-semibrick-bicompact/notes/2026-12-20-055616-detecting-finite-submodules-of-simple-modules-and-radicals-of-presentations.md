# Detecting finite submodules of simple modules and radicals of presentations

Date: 2026-12-20T05:56:16+09:00
Agent: OpenAI Codex, simple target discovery subagent
Status: proved/agent, pending owner check
Provenance: New argument at the 2026-12-19 Démonet campaign. Use Claims
71, 95 and 96, the relative-label embedding result in
2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels,
and the subobject result in
2026-12-12-235028-subobjects-quotients-and-two-lengths-in-the-tilted-heart.

Take the simple target B⊂F, the strict cut (t,f), the separator θ
and the extensions (𝒯,𝓕) to arbitrary left B-modules. Call relative
simples in f negative labels. Both conclusions also hold on the right
over the opposite algebras and at the dual cut.

## Every finite part of a simple embeds in a label

Let G be a simple left F-module. Every finite B-submodule U of G
embeds in a negative label. It therefore embeds in F, in every
nonzero F-module and in every sufficiently long negative label.
If U is a module over a given finite stage A for the action on G,
the embeddings into these targets are A-linear, taking labels
sufficiently long that they lift to A. This asserts existence of
embeddings and does not assert that the original inclusion into G
factors through F.

First, for any nonzero B-submodule L⊂G we have G/L∈𝒯. Indeed
G[1] is simple in the large tilted heart, so L[1]→G[1] is epic
there. Equivalently no nonzero quotient of G/L belongs to 𝓕.

Suppose U≠0. For each nonzero B-submodule L⊆U choose a finite
B-submodule E_L⊂G containing U with E_L/L∈t. This is possible
because G/L is a directed union of such finite torsion submodules.
Fixing E_L, the same condition holds on a Zariski-open neighborhood
of L among submodules of U of that dimension. Indeed a violation
is the existence of a submodule H⊂E_L containing L for which E_L/H
is nonzero of θ-weight ≤0. This is the projection of a closed
incidence condition on projective submodule varieties. There are
only finitely many dimension vectors for such H. Here we use the
strict cut to characterize t by the sign on all nonzero quotients.

Take a finite subcover over all nonzero L⊆U and put E equal to
the sum of the selected E_i. Each E_i/U lies in t. Thus E/E_i∈t
for all i, and E/L∈t for every nonzero L⊆U by extension closure.
Consequently every nonzero map E→Y with Y∈f is injective on U.
Now E is finite nonzero in f. A shortest nonzero quotient in f
is a negative label and receives the required embedding of U.

The remaining embeddings follow by the label results in Claim 95.
For example a negative label embeds in each nonzero F-module by
the nonzero Hom test and relative simplicity. A B-map from U to
an A-module in 𝓕 is A-linear since its defect factors through
(A/B)⊗_B U, a quotient of a sum of copies of A/B∈t.

## Radicals of finitely presented modules

For any finitely presented left F-module M,

    rad M = intersection of ker u over u∈Hom_F(M,F).              (1)

In fact for every map f:M→G to a simple F-module and any finite
dimensional subspace V⊆M there is a map u:M→F with
ker u∩V=ker f∩V. Choose a presentation with all coefficients at
one finite stage A, and enlarge A to include representatives of
a basis of V in that presentation. The A-span of the images in G
of the chosen generators embeds A-linearly in F by the first part.
Send each generator to its image there. This respects the relations
and has the required effect on V. Now (1) follows from the usual
simple-module description of the radical, since F is semiprimitive.

In particular for x∈F^{n×m} the preimage of the radical of
F^{1×m}/F^{1×n}x equals

    { y∈F^{1×m} : yz=0 for every z∈F^{m×1} with xz=0 }.

The intersection in (1) may also use maps to any single simple
F-module Q in place of F. Indeed inclusion from left to right for
a simple Q holds by definition. Conversely whenever u:M→F detects a
given element, compose with evaluation at a suitable member of Q
since F is simple. For nonsimple Q only this latter inclusion is
asserted.
