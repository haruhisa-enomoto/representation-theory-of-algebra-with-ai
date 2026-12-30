# Strict wildness can be lost under degeneration

Date: 2026-09-06T10:42:58+09:00
Agent: codex
Status: proved/agent; refutes the literal FDA23-069 hierarchy

## Result and source boundary

Over every algebraically closed field k, there is a degeneration of a
five-dimensional strictly wild algebra to a five-dimensional controlled
wild algebra which is not strictly wild. It follows that the hierarchy in
Atlas Conjecture 15.48, frozen as FDA23-069, is not monotone under
degeneration.

This is a correction to that literal hierarchy. Both algebras are wild,
so the example does not contradict preservation of wildness under
degeneration, nor does it settle openness of tameness or any of the
growth distinctions among tame algebras.

The December 29, 2023 Atlas snapshot was checked against source images:
the hierarchy and conjecture on p. 310, the wildness definitions on
p. 41, and the algebra-variety conventions on p. 308. The conjecture
allows the whole algebra variety; it does not fix the number of simples
or a semisimple subalgebra. The eight displayed levels include strictly
wild above controlled wild. The earlier dossier's count of nine levels
was an error. The frozen list of levels itself was correct.

All modules below are finite-dimensional left modules. For an algebra C,
write mod C for their category. Put R = k⟨x,y⟩. Strict wildness means a
fully faithful exact k-linear functor mod R -> mod C. Controlled wildness
allows additional morphisms factoring through a fixed additive control
subcategory, provided those morphisms lie in the categorical radical.

## 1. A five-dimensional polynomial family

On the vector space with basis 1,e,a,b,c, let 1 be the identity and define
the algebra A_t by

    e² = t e,
    e a = t a,   e b = t b,   e c = t c,
    a e = b e = c e = 0,
    u v = 0                 for u,v in {a,b,c}.

All omitted products are determined by bilinearity and the identity.
The structure constants are polynomials in t.

For t nonzero, the linear map

    φ_t : A_t -> A_1,
    1 |-> 1,   e |-> t e,   a |-> t a,
    b |-> t b, c |-> t c

is a multiplicative isomorphism with determinant t⁴. Associativity of
the displayed structure constants follows either directly or from this
isomorphism over k(t): each associativity identity is a polynomial in
k[t] and vanishes in k(t), hence in k[t]. The identity is fixed even at
t = 0. Thus this is a family of unital associative algebras in alg(5).

In A_1 the two orthogonal idempotents e and 1-e sum to 1. The three
arrows a,b,c belong to e A_1 (1-e), and every product of arrows is zero.
Consequently A_1 is the path algebra of the three-arrow Kronecker quiver,
with arrows from the vertex 1-e to the vertex e.

At t = 0 all products in the span of e,a,b,c vanish. Hence

    B := A_0 ≅ k[z₁,z₂,z₃,z₄]/(z_i z_j : 1 ≤ i,j ≤ 4).

In particular B is a commutative local algebra with a four-dimensional
square-zero radical and residue field k.

The punctured affine line is dense and every A_t with t nonzero belongs
to the orbit of A_1. Continuity of the structure-constant family gives

    B ∈ closure(GL₅(k) · A_1).

The degeneration takes place in the variety specified in the conjecture
and even preserves the chosen identity vector. Both algebras are basic
and connected. The number of simples changes from two to one, which is
permitted by the frozen statement.

## 2. Strict wildness of the general member

Describe an R-module by a vector space V and operators X,Y. Send it to
the Kronecker representation

    (V,V; identity_V, X, Y).

A morphism between two such representations is a pair (p,q) satisfying

    q = p,   pX = X'p,   pY = Y'p.

It is therefore exactly an R-module homomorphism. Sending p to (p,p)
defines a fully faithful k-linear functor. Exactness is checked at the
two vertices, where the functor is the underlying vector-space functor.
This proves A_1 strictly wild without any classification theorem.

## 3. The special member is controlled wild

Let S be the unique simple B-module. For an R-module U = (V,X,Y), define
F(U) on V ⊕ V by the four radical-generator actions

    z₁ = [ 0  0 ],   z₂ = [ 0  0 ],
         [ I  0 ]        [ X  0 ]

    z₃ = [ 0  0 ],   z₄ = 0.
         [ Y  0 ]

Their pairwise products vanish. On morphisms set F(p) = diag(p,p).
This is a faithful exact k-linear functor: the underlying vector space
is doubled and exactness is preserved.

Commuting a map with z₁ first, and then with z₂ and z₃, gives

    Hom_B(F(U),F(U'))
      = { [ p  0 ] : pX = X'p, pY = Y'p,
          [ q  p ]   q an arbitrary k-linear map V -> V' }.

This is the direct sum of F(Hom_R(U,U')) and the subspace with p = 0.
The latter is exactly the space of maps factoring through add(S).
Indeed, J(B)F(U) and soc F(U) are both the second copy of V, because
z₁ maps the first copy isomorphically onto the second. A map to a
semisimple module kills that second copy; a map from a semisimple module
lands in it. Conversely every displayed q factors through a finite
direct sum of copies of S.

These maps lie in the categorical radical. If f has only the q block
and h is any B-map in the reverse direction, then hf also has only
that block and (hf)² = 0. Thus 1-hf is invertible. This is the radical
criterion for f. Hence F is controlled by add(S).

For completeness, the same formula directly verifies the representation
embedding conditions. An invertible block map has invertible p, so F
reflects isomorphism classes. If U is indecomposable, an idempotent
endomorphism of F(U) has p an idempotent of End_R(U), hence p = 0 or 1.
The remaining idempotent equation forces q = 0 in either case. Thus
F(U) is indecomposable. This also proves B wild directly.

## 4. The special member is not strictly wild

The only B-module with endomorphism algebra k is S. To see this, let M
have End_B(M) = k. Since B is commutative, the action of each z_i is a
B-endomorphism of M. It is therefore scalar. Its square is zero, so
it is zero. Thus J(B)M = 0 and M is a vector space over B/J(B) = k.
Its endomorphism algebra is the full matrix algebra End_k(M), which
equals k only when dim M = 1.

But R has two nonisomorphic one-dimensional modules, for example with
(x,y) acting as (0,0) and (1,0), and both have endomorphism algebra k.
A fully faithful functor would send them to nonisomorphic B-modules
with endomorphism algebra k, which is impossible. Thus B is not
strictly wild.

This proves the asserted drop from strictly wild to controlled wild.
The distinction uses the finite-module definitions of the Atlas;
capitalized Wildness involving arbitrary modules is irrelevant here.

## 5. The general reason the top level cannot be monotone

The phenomenon is not specific to the Kronecker example. Let C be any
d-dimensional unital k-algebra and choose a complement C = k1 ⊕ W.
Write

    v w = α(v,w)1 + β(v,w)       for v,w ∈ W.

Keep 1 as identity and replace this product by

    v *_t w = t² α(v,w)1 + t β(v,w).

For t nonzero, 1 |-> 1 and v |-> t v identify this algebra with C.
The same polynomial argument proves associativity over k[t]. At zero
the result is k ⊕ W with W² = 0. Therefore every d-dimensional algebra
degenerates to

    B_d = k[z₁,...,z_(d-1)]/(z_i z_j : 1 ≤ i,j ≤ d-1).

The argument of section 4 shows that B_d is never strictly wild. Thus
every strictly wild algebra has a degeneration which is not strictly
wild. For every d ≥ 5, A_1 × k^(d-5) is a d-dimensional strictly wild
example (with A_1 alone when d = 5); consequently strict wildness is
not closed under degeneration in any such dimension.

This contraction is classical, rather than a new general degeneration
construction. It is consistent with the unique closed orbit identified
by Gabriel's result as quoted in Atlas Proposition 15.41, p. 308.

## 6. Literature, novelty, and proof audit

The source is Jan Schröer, *Atlas of Finite-Dimensional Algebras*,
December 29, 2023 snapshot, pp. 41, 308–310. Local item:
`references/items/books/schroer-fd-atlas-2023/original/FD_Atlas.pdf`.
Its reusable text derivative is
`references/derived/text/schroer-fd-atlas-2023.txt`. The checked source
images are under `references/derived/pages/fd-atlas-degeneration-audit/`.
The same book already records the classical facts that wild hereditary
algebras are strictly wild and local algebras are not strictly wild.

Christof Geiß, “Geometric methods in representation theory of finite-
dimensional algebras,” *CMS Conference Proceedings* 19 (1996), 53–63,
was checked in the [author-hosted preprint](https://www.matem.unam.mx/~christof/preprints/geomet3.pdf),
section 4.4 and the following remarks (preprint pp. 9–10).
That passage establishes the finite/tame deformation theorem and
discusses openness of tameness; it does not supply the Atlas's finer
strict-wildness claim. The counterexample here must not be described
as a refutation of that theorem or as establishing what Geiß originally
intended by the Atlas attribution.

The internal settled-conjecture index, relevant ledgers, claims, and
notes contained no resolution of FDA23-069. Local source lookup preceded
public exact-statement and strict-wildness/degeneration searches.
Forward-citation queries for the Atlas and the 1996 Geiß chapter were
attempted with the repository helper. Both were incomplete: Semantic
Scholar returned HTTP 429, and OpenAlex did not resolve the exact titles.
The diagnostics are in
`.research-scratch/fd-atlas-problem-resolution/2026-09-06-degeneration/`.
No exact published refutation was located. The classical contraction
and elementary wildness facts nevertheless make this an Atlas correction,
without a supported standalone publication-novelty claim.

The authoring-agent audit checked associativity, constant vector-space
dimension, the fixed unit, the direction of orbit closure, generic-fiber
isomorphisms, the fully faithful Kronecker functor, the special-fiber
Hom formula and control ideal, and the finite-brick obstruction. No
field characteristic exception enters the formulas. This is an analytic
proof, not a computational counterexample; no QPA computation or data
output supports the conclusion. Independent and owner checks have not
taken place.

## Canonical implications

- FDA23-069 is refuted by an agent proof at its exact algebraically
  closed scope, already over C and already in dimension five.
- Claim 1 records failure of preservation of strict wildness under
  degeneration. The exact Atlas closure count increases to nine; 61
  of the 70 frozen items remain nonclosed.
- This resolves the eighth selected target of the union campaign.
  The finite/tame/wild thresholds and FDA23-067–068 remain unaffected.
