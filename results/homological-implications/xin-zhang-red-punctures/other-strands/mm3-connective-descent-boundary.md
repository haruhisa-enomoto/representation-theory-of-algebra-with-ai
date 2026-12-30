# Direct connective dg descent: the comparison still missing

Constructing author: `/root/fresh_candidates`, 2026-09-28.
Bounded continuation of Martínez--Mendoza Conjecture 3 after the
square-zero result was recorded as HI215. No independent audit or
recheck of previous arguments was performed. No full resolution is
claimed; no computation is a dependency.

## A direct descent fact

Let E→D be a morphism of cohomologically nonpositive dg algebras. Suppose
H⁰(E)→H⁰(D) is surjective with nilpotent kernel J. Then

    −⊗_E^L D : D^−(E) → D^−(D)

is conservative.

Indeed, for a nonzero bounded-above right E-module X put
s=max{i:H^i(X)≠0}. The usual connective tensor bound and its top-degree
edge map give

    H^s(X⊗_E^L D) ≅ H^s(X)⊗_(H⁰E) H⁰D
                  ≅ H^s(X)/H^s(X)J.

This quotient is nonzero: if H^s(X)=H^s(X)J, nilpotence J^r=0 would
imply H^s(X)=H^s(X)J^r=0. No finite-generation assumption is needed.
The top-degree formula follows by using a nonpositive dg model for E
and a bounded-above semifree resolution, or the connective tensor
spectral sequence. This is a direct whole-quotient argument; it makes
no assertion about the cohomology of separate ideal layers.

## Application of the fact and the unresolved comparison

Use the already established MM3 reduction. Put B=A/I,
R=the truncated minimal A-projective resolution, Q=B⊗_A R≃M, and

    E=End_A^•(R)^op,  D=End_B^•(Q)^op.

The supplied hypotheses give nonpositive E,D and surjectivity on H⁰.
The strict kernel V of E→D consists of endomorphisms with image in IR,
so V is nilpotent when I is nilpotent. Its image in H⁰(E) is also
nilpotent. Thus the preceding conservativity fact applies. Moreover,
in this specific MM3 situation D has cohomology only in degree zero,
because Q is a classical tilting module.

There is a canonical comparison of A--D bimodules

    ρ : P=R⊗_E^L D → Q.

Its cone is bounded above. Conservativity would prove that ρ is an
isomorphism if one could first prove that ρ⊗_E^L D is an isomorphism.
But no such identification follows from the ordinary equality
B⊗_A R=Q. Explicitly, the source and target after this dg base change
are

    R⊗_E^L D⊗_E^L D → Q⊗_E^L D,

not simply Q→Q. Tensoring with D a second time cannot be replaced by
the identity: D⊗_E^L D has higher Tor in general.

The corresponding A-side expressions are also distinct:

    B⊗_A^L P ≃ Q⊗_E^L D,
    B⊗_A^L Q ≃ (B⊗_A^L B)⊗_B^L Q.

Thus a compatible comparison of the two derived self-intersections
D⊗_E^L D and B⊗_A^L B, transported by Q, is still required. The
ordinary termwise quotient only supplies the underived comparison.
The square-zero proof obtains the necessary comparison using the
D-bimodule structure on V and the B-module structure on IR. Those
structures are unavailable for a general nilpotent ideal, and this
continuation does not replace them.

## Outcome

Direct connective descent avoids the earlier layerwise Tor argument,
but proves only conservativity, not the required base-change
isomorphism. The completion/approximation route therefore remains
conditional on a new Morita-compatible self-intersection comparison.
No full nilpotent lifting theorem, MM3 resolution, or new counterexample
has been obtained. No fresh target selection, source fetch, canonical
edit, data output or manuscript change was undertaken.
