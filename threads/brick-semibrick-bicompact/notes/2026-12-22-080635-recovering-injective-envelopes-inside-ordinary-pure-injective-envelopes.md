# Recovering injective envelopes inside ordinary pure-injective envelopes

Date: 2026-12-22T08:06:35+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let k be countable and A E-finite. Take a maximal interval
I avoiding functorially finite classes. Use the
[least category 𝓜_I](2026-12-22-080217-the-least-definable-category-with-the-finite-submodules-of-an-infinite-brick.md) of the two lists of
finite modules and the realization

    Ψ: Mod R → 𝓜_I

[with pure embeddings](2026-12-22-080558-making-all-embeddings-of-module-categories-pure-on-the-finite-submodule-class.md), for any nonzero
locally finite-dimensional algebra R of at most countable
dimension over the center field L of this infinite label.
Write PE for the ordinary A-module pure-injective envelope
and E_R for the ordinary R-module injective envelope.

## The conclusions

* For any pure-injective Y in 𝓜_I the sum of the images of
  all maps from objects Ψ(V) into Y is a **pure submodule**
  Ψ(J_Y), with J_Y injective over R. One has naturally

      Hom_A(Ψ(V),Y) ≅ Hom_R(V,J_Y).

* For Y=PE(Ψ(V)) one obtains exactly E_R(V) as J_Y, with
  the envelope inclusion recovered. In particular

      PE(Ψ(V)) ≅ PE(Ψ(E_R(V))).

* Sending J to PE(Ψ(J)) gives a direct factor

      Inj(Mod R) / rad   ↪   Pinj(𝓜_I) / rad.                  (1)

  This is an embedding in the categories modulo the radical.
  Lifts of individual maps need not be canonical before
  taking the radical quotient.

Here Pinj means ordinary pure-injectives belonging to the
indicated definable category. In particular if V is simple,
PE(Ψ(V)) is indecomposable and its endomorphism ring modulo
the radical is End_R(V). Nonisomorphic simples give nonisomorphic
pure-injective envelopes even though **all generate exactly
the same definable category**.

## Proof

Denote by T(Y) the asserted sum. It is the image of a single
map from some Ψ(U), by preservation of sums and taking enough
maps to include each element. Hence by the purity theorem
T(Y) is in the image and pure in Y. Full faithfulness gives
the Hom formula. Since every ordinary monomorphism in Mod R
is sent to a pure monomorphism in Mod A, injectivity of J_Y
follows by extending to Y.

For Y=PE(Ψ(V)) use closure of definable categories under
pure-injective envelopes. If V⊆J_Y is not essential there is
a nonzero submodule W disjoint from it. The copy of Ψ(V⊕W)
in Y is pure by the same theorem. Projection onto Ψ(V)
followed by inclusion extends to an endomorphism of Y,
necessarily invertible by minimality, which is impossible
since it kills Ψ(W). Thus J_Y=E_R(V) up to the asserted
identification. Also any endomorphism fixing T(Y) is
invertible, so Y is the pure-injective envelope of T(Y).

For injectives J and K over R every map PE(Ψ(J))→PE(Ψ(K))
restricts to a map Ψ(J)→Ψ(K) by the trace description, and
every such map extends by pure-injectivity. The kernel of
restriction is contained in the categorical radical: every
identity minus any composite through such a map fixes the
enveloped submodule. Moreover an endomorphism invertible on
the trace is invertible, by lifting its inverse and using
this kernel assertion. These facts give full faithfulness
of (1) by the radical criterion with arbitrary composites.

In general PE(T(Y)) splits off Y. Extend the inclusion of
the trace into Y over its envelope and extend the inverse
on the trace back to that envelope. The resulting composite
is invertible by minimality. A complement C has zero trace.
Any map from the displayed summand to C vanishes on the
trace, hence is radical. For maps in the other direction
take composites back to the displayed summand and apply
the same criterion. This proves the direct factor assertion.
The simple case follows also directly from the locality of
the endomorphism ring of an indecomposable injective and the
restriction to its essential socle.

## The scope of that factor

Consequently for **any** family of at most κ=|k|^{ℵ₀}
L-algebras R_i of at most countable dimension, without local
finiteness, one has as a direct factor of Pinj(𝓜_I)/rad

    ∏_i Spec(Mod R_i).

Here Spec is the Gabriel–Oberst spectral category. Indeed
the [triangular matrices and disjoint copies](2026-12-22-022347-spectral-categories-of-arbitrary-countable-algebras-in-a-single-class.md#a-locally-finite-dimensional-algebra-for-arbitrary-r)
already give that factor inside Inj(Mod R)/rad for one
locally finite-dimensional R. Apply (1) once for that R.
The same examples there give κ disjoint superdecomposable
pure-injectives and κ pairwise distinct indecomposable
pure-injectives with any one prescribed countable-dimensional
L-division algebra as residue endomorphism ring. By using
the locally finite-dimensional algebras of the
[simultaneous realization](2026-12-22-080301-realizing-module-categories-with-countably-many-equations-at-one-infinite-label.md) one also
gets κ distinct indecomposable pure-injective envelopes
of simultaneous infinite almost torsion bricks with each
allowed locally finite-dimensional division algebra.

These are consequences about 𝓜_I. No identification of
this category with the [Ext-orthogonal minimal category](2026-12-22-022538-minimal-definable-categories-of-pure-injectives-at-wide-intervals.md)
is needed.
