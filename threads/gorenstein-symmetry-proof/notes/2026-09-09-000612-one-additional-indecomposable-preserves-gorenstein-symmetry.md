# Chen–Koenig audit for one additional indecomposable

Date: 2026-09-09T00:06:12+09:00
Agent: /root/gsc_n2 and /root/gsc_n2/tau_orbit_transport_audit; independently audited by /root
Status: proved/literature for the general theorem; proved/agent for its application to Λ(q).

## Conclusion and exact scope

Let Λ be a self-injective finite-dimensional algebra over a field. Let T be
a generator-cogenerator with add(τT ⊕ Λ) = add(T). For any indecomposable
Λ-module X, the algebra End_Λ(T ⊕ X) satisfies Gorenstein symmetry.

This is an application of Hongxing Chen and Steffen Koenig,
*Ortho-symmetric modules, Gorenstein algebras and derived equivalences*,
arXiv:1506.03337v1, Corollary `GSC-almost`. It does not require a finite
τ-orbit of X. It does not assert that either self-injective dimension is
finite, or calculate the common value when finite.

For the campaign's skew Markov algebra, take
T = Λ(q) ⊕ direct-sum_(λ in F) U_λ, where F is finite and every U_λ is
τ-fixed. Therefore adjoining any one indecomposable, in particular S₁,
cannot yield a Gorenstein-symmetry counterexample. The previously checked
four relative steps need not be continued to decide that discriminator.
The actual finiteness of the resulting two equal-or-both-infinite
self-injective dimensions remains a separate question.

The algebra-specific hypotheses are proved in the [finite-parameter
endomorphism note](2026-09-08-234425-finite-parameter-endomorphism-algebras-are-two-gorenstein.md), independently audited by /root. The source
statement and its application were also checked by /root.

## Exact source checks

Local source:
`references/items/arxiv/1506.03337v1/source/arxiv-source.tex`.

- Lines 124–132: title and authors checked directly.
- Lines 1491–1501: `n+2-G` identifies add(M) = add(M⁺) and
  add(M) = add(M⁻) with the relevant ortho-symmetric condition.
- Lines 1526–1529: the paper explicitly extends the equivalence among
  conditions (1), (2), (4) to n = 0 and uses it to define
  0-ortho-symmetry. One must use this extension; vacuous degree-zero
  orthogonality alone would not express the condition.
- Line 1266: all results of the higher AR and one-sided dimension
  subsections remain valid at n = 0.
- Lines 1577–1615: `almost-ortho-symmetric` states and proves equality
  of the two finite self-injective dimensions after adjoining one
  indecomposable outside the τ-stable summand.
- Lines 1620–1624 define almost n-ortho-symmetry; lines 1632–1636
  give precisely the Gorenstein-symmetry conclusion.

For n = 0, M⁺ = τM ⊕ DΛ and M⁻ = τ⁻¹M ⊕ Λ, with redundant
summands removed when taking a basic representative. Since Λ is
self-injective, the displayed hypothesis on T gives both additive
equalities. All modules are 0-rigid. Passing to a basic representative
does not change the conclusion, by Morita invariance.

If X already belongs to add(T), or τX ≅ X, then T ⊕ X remains
τ-stable and the earlier ortho-symmetric case applies. Otherwise the
nontrivial hypotheses of `almost-ortho-symmetric` hold. In particular,
τX and τ⁻¹X cannot enter add(T): applying the inverse stable equivalence
would put X there. Thus the relevant two additive categories intersect
exactly in add(T).

The paper's left-module action convention may put a conventional
endomorphism ring on the opposite side. The conclusion is invariant
under passing to the opposite algebra, so this causes no ambiguity.

## Independent audit of the partial-tilting step

The key lemma is `almost-complete`, source lines 524–565. Write the basic
regular module of an algebra B as P ⊕ Q, where P is the unique omitted
indecomposable projective. Suppose Y is indecomposable and nonprojective,
and Q ⊕ Y has finite projective dimension m and no positive self-Ext.

1. In a minimal projective resolution of Y, its final term P_m has no
   summand in add(Q). Indeed, Ext^m(Y,Q) = 0 makes the map
   Hom(P_(m−1),Q) → Hom(P_m,Q) surjective; a projection from a Q summand
   of P_m would then factor through the radical differential, which is
   impossible. Therefore P_m is a positive sum of copies of P.

2. Self-orthogonality of the resolution complex implies every map
   P_m → P₀ is null-homotopic. Its two possible boundary terms factor
   through radical differentials. Thus every such map is radical,
   excluding a P summand from P₀.

3. Inductively assume P₀,...,P_(i−1) lie in add(Q). Any map P_m → P_i
   extends to a map from the resolution complex to its positive shift:
   exactness of Hom(−,Q) supplies the earlier components. Again the map
   is null-homotopic, so its P_m → P_i component is radical. This excludes
   a P summand from P_i. Consequently every earlier projective term
   lies in add(Q).

4. Each short exact piece is add(Q)-split. Hom(Q,−)-exactness follows
   from projectivity of Q, and Hom(−,Q)-exactness follows by dimension
   shifting the vanished Ext groups. The correspondence of non-Q
   indecomposable ends under a minimal add(Q)-split sequence, applied
   repeatedly, forces P_m to be indecomposable. Hence P_m ≅ P.

Thus the resolution reads
0 → P → Q_(m−1) → ... → Q₀ → Y → 0 and supplies the missing
tilting coresolution. The source's formal m = 0 sentence is irrelevant
here: Y is nonprojective, so m ≥ 1.

In the application, finite self-injective dimension makes the canonical
tail module Hom(V⁻,V) a partial tilting module; see source lines
1243–1255 and 1613. It consists of all projective summands except
Hom(X,V), together with the single indecomposable nonprojective
Hom(τ⁻¹X,V). The lemma therefore makes it tilting. Lines 1233–1255
identify this completion with finite self-injective dimension on the
opposite side. This is the exact step unavailable after replacing the
single indecomposable complement by several unrelated summands.

## Boundary of the original finite-τ-orbit idea

No theorem for arbitrary finite τ-orbits was proved in this audit.
The basic transport issue is concrete. For
M_i = Λ ⊕ τ^i(M_nonprojective), let F_i be the relative exact structure
whose conflations remain exact under Hom(M_i,−). Its relative
projectives are add(M_i), and its relative injectives are add(M_(i+1)),
by AR duality. In the stable category, τ transports approximation
triangles for M_i to approximation triangles for M_(i+1).

Thus a finite M_i-resolution of M_(i+1) transports to a finite
M_(i+1)-resolution of M_(i+2). It does not thereby become an
M_i-resolution: exactness against Hom(M_i,−) has changed. A finite
cycle of the objects does not on its own repair this mismatch.

This is a gap in that particular proposed argument, not a refutation of
the broader finite-τ-orbit implication. The present mixed generator is
already covered by the one-complement theorem above.

## Canonical implications

Claim 90 excludes adjoining a single indecomposable to any of the
τ-stable finite-parameter generators of claim 89 as a GSC counterexample.
The theorem supplies symmetry, not finiteness or a numerical bound. A
generator with two additional non-τ-fixed summands need not meet its
hypotheses; no assertion of failure or success is made for that case.
