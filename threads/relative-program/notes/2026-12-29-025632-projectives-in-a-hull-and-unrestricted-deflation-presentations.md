# Projectives in a hull and unrestricted deflation presentations

Date: 2026-12-29T02:56:32+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let C be an idempotent-complete Hom-finite extriangulated category over
a commutative Artinian base, with enough projectives. Let T be a finite
deflation-closed family, B its hull and p a projective deflating onto
a generator of T. Use finite contravariant modules on T and put

    W = D C(p,−)|T,       V₀ = {}^⊥W in mod T,       h_t = T(−,t).

Here D denotes Artin duality and the perpendicular is for Hom. Then
for each t in T the following are equivalent.

* There is a deflation P → t with P projective in the inherited
  structure on B.
* The representable h_t has a left V₀-approximation.

Consequently **V₀ is compact if and only if B has enough projectives**.
In that event B even has a finite projective generator. Under the AR
hypotheses of [claim 114](../CLAIMS.md#114-equidistribution-with-full-hull-under-ar-duality),
this gives the converse to the
[compactness test after removing the objects forced by zero](2026-12-27-175655-removing-the-objects-forced-by-zero-from-the-obstruction.md).
In particular it is enough to find projective deflations onto the
finitely many summands of the chosen generator of T.

## Presentations

We recall the setting also for the assertion without AR duality.
Here B is the category of objects admitting an inflation into T.
Indeed this category is inflation-closed. For a deflation Y → Z
out of it, take a conflation Y → a → c with a,c in T and push
out along the deflation to get Z → d → c. The common-source
construction gives a deflation a ⊕ Z → d. Precompose by the
identity on a plus Y → Z. The composite is a deflation factoring
through a by commutativity, so a → d is a deflation by cancellation.
Thus d lies in T. This proves deflation closure and the hull assertion.
The inherited extriangulated structure uses only these two closures,
as in [the restriction argument](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md).
All ambient conflations whose middle lies in B have all three terms
in B. The common-source construction and cancellation used here are
the ones in the full-hull proof, §§2–3.

For any X in B we can take a conflation

    X ─i→ a ─q→ c

with a,c in T and i a left T-approximation. Append such an
approximation to an inflation into T, using finite Hom and finiteness
of T. The third term stays in T. For a deflation e:X → t with t in T
factor e = v i. Then

    d = (v,q) : a → t ⊕ c

is a deflation. Indeed lift the c-component of any map from an
ambient projective through q, then correct the t-component using
the deflation e and the map i. Lifting a projective deflation onto
the target suffices by cancellation.

As in the [unrestricted presentation test, §1](2026-12-27-175655-removing-the-objects-forced-by-zero-from-the-obstruction.md),
a presentation h_a → h_b → M → 0 by f:a → b has M in V₀ exactly
when f is a deflation. This uses surjectivity of C(p,f) and
cancellation.

## The individual approximations

Given e:P → t from a B-projective, form d as above for X=P.
Take the map

    h_t → coker h_d

induced by the inclusion of t in t ⊕ c. It is a left V₀-approximation.
Indeed a map h_t → M for M in V₀ is represented by some u:t → b
in a presentation by a deflation f:a′ → b in T. Lift u e through f
using projectivity in B. The lift factors through i, giving w:a → a′
with f w i = u v i. Hence f w − u v = s q for some s:c → b by
weak exactness. The row (u,s) induces the desired factorization.

Conversely represent a left V₀-approximation of h_t by u:t → b
in a presentation by a deflation f:a → b in T. Pull back along u
to get a deflation e:X → t and a map j:X → a with f j = u e.
Here X is in B since the pullback middle inflates into a ⊕ t.
We claim that e factors through every B-deflation e′:Y → t.
Choose i′:Y → a′ and d′=(v′,q′):a′ → t ⊕ c′ as above. Apply the
approximation to the map h_t → coker h_{d′} given by the inclusion
ι:t → t ⊕ c′. Lifting through the presentations gives maps s,w,h
with

    s:b → t ⊕ c′,       s f = d′ w,       s u − ι = d′ h.

Thus d′(w j − h e) = ι e. The q′-component vanishes, so w j − h e
factors as i′ r for r:X → Y. The first component gives e′ r = e.

Pass to the right minimal part of e. This retains the deflation
property by cancellation, and the factorization property by
restriction. For every B-deflation onto its source the composite
is another deflation onto t. Factor the minimal map through that
composite. Right minimality makes the resulting endomorphism of
the source invertible, so the deflation onto the source splits.
This is projectivity in B.

## The whole hull

If every h_t has a left V₀-approximation, the sum of the targets
for the indecomposables of T generates V₀ even under finite sums
and quotients. Factor a presentation epimorphism onto any member.
Conversely compactness gives these approximations by
[bicompactness](../../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md)
since V₀ is a left perpendicular to a single finite module.

Compactness gives covariant finiteness of B in C by
[the approximation construction](2026-12-27-175655-removing-the-objects-forced-by-zero-from-the-obstruction.md#3-lifting-the-larger-approximations).
To clarify its scope here, use a presentation by a left
T-approximation of each X in B as above. Its cokernel module is
in V₀ by the deflation test. In
[the two lifting steps](2026-12-27-172101-a-torsion-class-detects-one-sided-hulls.md#4-from-approximations-of-modules-to-approximations-in-the-hull)
one uses only left V₀-approximations of the indicated finite
modules, projective deflations onto the finitely many t, and the
Hom sequences and conflation axioms. In particular the construction
of the maps killed by i uses the projectives, with no need for
an AR translate or injectives. A minimal left B-approximation of
an ambient projective is B-projective by
the boundary argument, §6.
This gives enough projectives. The converse now follows from the
individual approximations.

Finally take a fixed conflation Ωt → P_t → t for each indecomposable
of T with P_t projective in B, and use their sums. Given X → a → c
as above pull back along P_c → c inside B. The resulting middle is
X ⊕ P_c by projectivity, and we have a conflation

    Ωc → X ⊕ P_c → a.

Pull back once more along P_a → a. This gives a deflation
Ωc ⊕ P_a → X ⊕ P_c by projectivity again. Here we used the
pullback of two deflations, with the two kernel conflations, by
the common-target construction, source lines 1470–1523. Thus the P_t together with
the Ωt deflate onto all objects up to sums. Taking projective
deflations onto the finitely many Ωt gives a finite projective
generator of B.

Under the AR hypotheses, B is already contravariantly finite,
and functorial finiteness gives enough projectives. Compactness
of V₀ is equivalent to compactness after removing Q(0) by the
[trace argument, §2](2026-12-27-175655-removing-the-objects-forced-by-zero-from-the-obstruction.md#2-compactness-after-deletion).
Hence both module tests of claim 117 are exact. The dual assertions
hold with all directions reversed.
