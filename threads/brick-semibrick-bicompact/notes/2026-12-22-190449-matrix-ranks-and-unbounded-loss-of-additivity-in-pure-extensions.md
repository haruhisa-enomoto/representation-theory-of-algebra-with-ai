# Matrix ranks and unbounded loss of additivity in pure extensions

Date: 2026-12-22T19:04:49+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use [the category 𝒞 and the tests at ultrafilters](2026-12-22-190342-subquotients-detected-by-traces-at-an-ultrafilter.md)
for split finite-dimensional E-finite A at I=[u,s].
The numbers of copies d_ξ are superadditive on short exact
sequences. The differences can be prescribed independently at
many labels in an extension of just two simples.

**Theorem.** Given any unbounded sequence of negative labels
at s and any positive integers r_i, one can take a subsequence
B_i as in the [pattern theorem](2026-12-22-190238-arbitrary-multiplicity-patterns-inside-unions-of-individual-negatives.md) and additionally
find two fixed distinct scalar simples G,H in 𝒞 and a k-linear
injection

    ∏_i (Mat_{r_i}(k) ⊕ k) / ⊕_i (Mat_{r_i}(k) ⊕ k)
                            ↪ PExt¹_A(H,G).                     (1)

For a sequence (M_i,λ_i) the middle term Y has, at B_i,
multiplicities on a fixed finite generating part given by

    2 + rank M_i       if λ_i=0,
    ∞                  if λ_i≠0.                               (2)

A generating part means one generating over the operator
algebra F. The sequence of values for any such finite part
is well-defined off a finite set. The ends have value 1 at
the B_i for all sufficiently large i on their respective
finite generating parts. Globally w(G)=w(H)=1 and w(Y)=2.
All nonzero classes in (1) give bricks, and distinct lines
in its domain give Hom-orthogonal middle terms. The modules
can all be taken simultaneously over I, killing any prescribed
countable collection of coherent tests vanishing on 𝓜_I.

## Fixing the two ends

Use the reference union J of the pattern theorem as G, with
the interleaved chain of finite stages

    U_i → B_i → U_{i+1}.

Take the U_i simultaneous and orthogonal to W. The B_i
come from the prescribed list and need not be simultaneous.
Write a_i,b_i for the two arrows respectively. Choose the
stages sufficiently far apart for the following additional
requirements, compatible with every threshold in the
pattern theorem.

* There are at least r_i+2 independent maps U_i→B_i and
  at least r_i+2 independent maps B_i→U_{i+1}. We can take
  a second embedding a′_i independent of a_i killing the
  first i prescribed tests. For this use the increasing
  spaces of maps to the reference union as in that theorem.
* For every nonzero v∈U_i some c:U_i→U_{i+1} satisfies
  cv∉Tr_{B_i}(G). This is the nonzero evaluation test (2)
  there, first taking B_i large for U_i, then U_{i+1}
  large for B_i.

Take H along the same stages using a′_i,b_i. Both unions
kill the tests (include the tests for W), and both are
simples by the argument for [towers of powers](2026-12-22-184912-the-minimum-number-of-copies-needed-around-finite-parts-of-an-infinite-simple.md).
They have scalar endomorphisms and zero Hom both ways by
the morphism calculation there since the two composites
at each step are independent. Fix nonzero g∈G and h∈H in
the initial stage, writing g_i,h_i for their images in U_i.
Choose c_i as in the second requirement for v=h_i.

## The extension and its rank

Choose f₁,…,f_{r_i}:U_i→B_i independent together with a′_i,
and l₁,…,l_{r_i}:B_i→U_{i+1} independent together with b_i.
At each step omit i on these chosen lists. Use a tower of
two copies of each U_i with transitions

    [ b_i a_i     z_i     ]
    [    0      b_i a′_i  ],

    z_i = λ_i c_i + Σ_{p,q} (M_i)_{pq} l_p f_q.

This gives an ordinary pure short exact sequence

    0 → G → Y → H → 0,

as a filtered colimit of split sequences, with injective
transitions. Thus Y belongs to 𝒞 by pure extension closure
and the same holds at the other endpoints and intermediate
pairs. The tests still vanish by exactness of coherent
tests on pure sequences. The class depends linearly on
the off-diagonal sequence, since the diagonal pullback
and sum pushout for Baer addition at each stage add those
entries. Sequences of finite support yield split classes
by taking a tail.

Use the generating pair in Y coming from (g₁,0),(0,h₁).
These two vectors generate over F because the end terms
are simple F-modules. At stage i they have the form
(g_i,0),(v_i,h_i). In the next stage the first vector
is in the copy of B_i given by (b_i,0), with nonzero
coefficient a_i g_i. The second has contributions from
this copy and from (0,b_i), with the latter coefficient
a′_i h_i. If λ_i=0 its further contributions are through
the copies (l_p,0) with coefficients Σ_q (M_i)_{pq} f_q h_i.
All these maps from B_i are independent in Y. The vectors
a′_i h_i,f₁ h_i,…,f_{r_i} h_i are independent in B_i
by joint evaluation. Thus the first vector in the pair
uses one dimension and, modulo that coefficient map,
the second contributes precisely 1+rank M_i. The
[tensor calculation](2026-12-22-184544-preserving-the-number-of-copies-of-a-negative-label-around-a-finite-submodule.md) proves (2) in
the finite case, also for the A-span of the two vectors.

If λ_i≠0 subtract the contributions in these copies from
the second vector. The remainder belongs to G and equals
λ_i c_i h_i there. It is outside Tr_{B_i}(G). Since this
trace is G∩Tr_{B_i}(Y), we get the infinite case of (2).

For a split extension G⊕H the multiplicity on the standard
generating pair at each B_i is two. The eventual agreement
of generating parts therefore proves injectivity in (1).
The bound w(Y)≤2 is immediate from the tower, and equality
follows from superadditivity at ultrafilters and (3) of
the preceding note. Finally any morphism of middle terms
preserves G and induces scalars α,β on G,H. For extension
classes η,η′ these satisfy αη=βη′. The kernel of the map
to the pair of scalars is zero by Hom(H,G)=0. This proves
both assertions on bricks.

## Consequences

Choose r_i→∞. For every nonprincipal ultrafilter ξ on
the indices, regarded as one on the B_i, both ends are in
ℬ_ξ with d_ξ=1. Taking λ_i=1 shows 𝒯_ξ is not closed under
pure extensions. Taking λ_i=0 and M_i invertible shows
ℬ_ξ is not closed under pure extensions **even with middle
term in 𝒯_ξ**. Constant ranks realize every finite value
≥2 for d_ξ(Y), and the faithful functor ω_ξ on ℬ_ξ fails
to be exact by any positive constant rank. In particular
an abelian subcategory closed under all subobjects and
quotients need not be wide.

The domain of (1) already gives |k|^ℵ₀ distinct lines.
Index a countable product by all
monomials in countably many variables, repeating each
infinitely often. Evaluate all the monomials at each
point of k^ℕ. The resulting sequences are independent
modulo finite support since polynomials interpolate on
any finite set of distinct points. This works over all fields.
