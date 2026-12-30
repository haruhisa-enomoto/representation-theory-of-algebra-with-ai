# When lifting higher translation is automatic, and what the simples miss

Date: 2026-12-16T13:18:10+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. A boundary for the functorial statement

Fix a commutative Artinian ring R and an integer n ≥ 2. Use finite
right modules over an Artin R-algebra Λ. Select a set Y of
nonprojective simple modules s such that

    Ext^i_Λ(s,Λ) = 0      for 0 < i < n,       τₙs is simple,         (1)

with τₙ = D Tr Ω^{n−1}, computed minimally. Let X be the translated
set. Write U and W for the Serre subcategories on Y and X. There
is always a [correspondence on objects](2026-12-16-112616-when-higher-ar-translation-sends-selected-simples-to-simples.md) preserving short
exact triples in both directions.

**Theorem.** The following conditions are equivalent, for this
single fixed n.

1. For every Λ and Y as above the correspondence is induced by
   an R-linear exact equivalence U → W.
2. For every Λ and Y as above U and W are R-linearly equivalent,
   even without prescribing the images of the simples.
3. R is a finite product of perfect fields (including the empty
   product if the zero ring is allowed).

For the positive statement decompose by the central idempotents of
R and use [the bimodule resolution construction](2026-12-16-112616-when-higher-ar-translation-sends-selected-simples-to-simples.md#5-a-functor-over-a-field).
Over a perfect field every finite-dimensional semisimple algebra
is separable. Indeed after extension to an algebraic closure, the
centres of the simple factors split into products of fields since
they are finite separable, and central simple algebras over the
algebraically closed field are matrix algebras. Thus 3 implies 1,
and 1 implies 2. The converse is below.

There are even examples over an imperfect **field** in which U and
W admit no additive equivalence. In particular the graded
equidistribution result under the [local test](2026-12-16-113047-a-local-second-translation-test-for-the-graded-theory.md) at n = 2
goes beyond data coming from finite extriangulated categories.
The distinction is between a calculation on layers and the
multiplication in the local endomorphism rings of the projectives.

## 2. Put local rings at the vertices of a line

Put m = n+1. Take a field K finite over a residue field of R.
At each vertex i of the line 1,...,m take a local Artin R-algebra
B_i with residue K, radical J_i of square zero, and an identification
of J_i with the regular K-bimodule. Require the common R-action
on all the residues to be the prescribed one. No section of the
residue map is required.

Make Λ from the following matrix entries, writing paths in
traversal order.

* e_i Λ e_i = B_i.
* e_i Λ e_j = K for adjacent i,j, with the actions through the two
  residue maps. All other entries are zero.
* The product along i → j → i is field multiplication into
  J_i ≅ K. Every other product of two off-diagonal entries is zero.

This is an associative Artin R-algebra. Products with a diagonal
entry are associative by the bimodule condition, and both
associations of three off-diagonal factors vanish. The radical J
consists of all the off-diagonal entries and the J_i. Its square is
the sum of the J_i and its cube is zero. In the special case of dual
numbers at every vertex over K this is the ordinary zigzag algebra
of the line. For the classical presentation see
[Couture, §3](https://arxiv.org/abs/1509.08405v2)
(source lines 289–308 and 365–390).
The B_i in the construction above can have different characteristics
or even different commutativity properties. The variation is
invisible in the radical layers.

Let P_i = e_i Λ have simple top S_i. Its three layers are

    S_i,       ⨁_{j adjacent to i} S_j,       S_i.

The last is its entire socle by the nondegenerate return products.
The left projectives have the analogous layers. Hence P_i is the
injective envelope of S_i. Indeed its socle embeds in that envelope
and extending the map gives an injection, which is an isomorphism
by equality of lengths with D(Λ e_i). In particular Λ is selfinjective.
The Nakayama functor N is exact and sends each S_i to itself up
to isomorphism. One can see the latter by applying N to the top
presentation: N identifies the projectives with the injectives
and preserves their labels and radical maps.

## 3. Why all choices of the local rings give the same translation

Let A be the adjacency matrix of the line. Fix i and define

    v_{−1} = 0,    v₀ = e_i,    v_{j+1} = A v_j − v_{j−1},            (2)

using e_i also for a coordinate vector. For 0 ≤ j ≤ m−1 this is
the indicator, in steps of two, of

    1 + |i−1−j|,  3 + |i−1−j|,  ...,  m − |m−i−j|.

In particular v_{m−1} = e_{m+1−i}, v_m = 0. For a direct check
extend the vectors e_r by e₀ = e_{m+1} = 0 and odd reflection at
both endpoints. Then v_j is the sum of e_{i−j}, e_{i−j+2}, ...,
e_{i+j} by (2). Cancelling the terms reflected at the two walls
gives the stated interval and the zero vector at j = m.

These are the top vectors of Ω^j S_i up to j = m−1, with radical
vectors v_{j−1}. Indeed each syzygy is an indecomposable nonprojective,
by the stable syzygy equivalence and minimality for a selfinjective
algebra. It is killed by J². If the current top and radical are
v_j and v_{j−1}, the next syzygy has socle v_j since it contains
the whole socle of the projective cover. Its vector above that
socle is A v_j − v_{j−1}, by subtracting composition vectors.
When the latter is nonzero, the syzygy is nonsimple so its radical
is its socle. In fact a simple submodule outside the radical
would split off using a projection of the semisimple top. The
recurrence therefore continues up to the indicated last step,
where only the simple socle is left. Thus

    Ω^m S_i ≅ S_{m+1−i},              τₙ S_i ≅ S_{m+1−i}.             (3)

For the second assertion, the kernel of N applied to the differential
in degrees n to n−1 of a minimal resolution is τₙ S_i. By exactness
this is N Ω^{n+1} S_i. All vanishings in (1) hold by selfinjectivity.

For n = 2, for example, the syzygies of S₁ have successive lists
of layers

    S₁,         (S₂,S₁),         (S₃,S₂),          S₃.

The middle simple S₂ has top vectors e₂, e₁+e₃, e₂ and then
returns to S₂. The graph involution exchanges the ends.

## 4. The two support categories

Take Y = {1,2}. Then X = {m,m−1}. The algebra on the first support
is the factor killing all other idempotents. Its two projective
endomorphism rings are B₁ and K. Indeed the return path through
3 kills J₂, while no path through a deleted vertex contributes
to B₁. Similarly the other factor has rings B_m and K. Thus a
necessary condition for equivalence is

    B₁ ≅ B_m.                                                        (4)

The two rings must be isomorphic over R for an R-linear equivalence
and at least as rings for an additive equivalence. Equivalences
preserve indecomposable projectives, and the nondivision ring is
distinguished from K. Conversely any isomorphism over R of the
two rings, inducing the identity on the residue and preserving the
chosen socle identifications, gives the evident equivalence by
reflection. Only necessity is needed.

Here are the obstructions to condition 2 of the theorem. In each
case put B_i = K[ε]/(ε²) with its residue-field scalar structure
for all i > 1.

* **Nonsemisimple R.** Pass to a local factor with nonzero maximal
  ideal and then a quotient of length two, by killing the square
  and a hyperplane in the cotangent space. Use this quotient as
  B₁ and its residue field as K. Some element of the radical of R
  acts nontrivially on B₁ and by zero on B_m, precluding (4)
  over R. For R = ℤ/p² and B₁ = R the two rings even have different
  characteristics, so no additive equivalence is possible.
* **An imperfect field factor k.** Make all data algebras over k
  by projection. Choose b in k outside k^p, where p is the
  characteristic. Put K = k[u]/(u^p−b) and
  B₁ = k[t]/((t^p−b)²). The radical is generated by t^p−b and
  identifies with K. The element b has a p-th root in B_m but
  none in B₁. A root would reduce to u and hence be t plus a
  radical element. Its p-th power is t^p, different from b.
  This excludes a k-linear equivalence, proving the converse.

The second construction only uses the scalar obstruction. Here is
one over a field that rules out **every additive equivalence**.
Take K = 𝔽_p(u,v) and k = 𝔽_p(u^p,v^p), so K is finite over k.
Use the formal partial derivatives ∂_u and ∂_v, both k-derivations.
On K ⊕ K put

    (a,x)(b,y) = (ab, ay + xb + (∂_u a)(∂_v b)).

Take this as B₁. Associativity follows by expanding the Leibniz
rules for ∂_u(ab) and ∂_v(bc). The identity is (1,0) and k is
central. The second summand is the regular residue bimodule with
square zero. But the commutator of (u,0) and (v,0) is (0,1).
Thus B₁ is noncommutative and B_m commutative.

## 5. What this says about the equidistribution theory

Take m = 3, Y = {1,2}, X = {3,2} in either example with no additive
equivalence. The local second-translation test applies on proj Λ.
Here the testing boundaries are the single labels 3 and 1. In the
left test vertex 1 is compulsory since there is no map from 3 to 1.
The remaining neighbour maps survive whenever both endpoints do.
The closed sets on the two sides are

    {1}, {1,2}, {1,2,3}       and       {3}, {3,2}, {3,2,1}.

Thus there is a nontrivial equidistribution, with polynomial
q + q² + q³. Yet no extriangulated structure on proj Λ can give
these prescribed projective and injective boundaries. Its defect
duality would yield an additive equivalence of U and W by
[the categorical proof, §1](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md#1-three-facts-about-the-boundary).
This is impossible by (4). No assertion about other realizations
of the same numerical mesh is intended.

## Canonical implications

The arbitrary-base functorial lifting question for (1) has a negative
answer, already in degree two. The uniform linear lifting property
characterizes products of perfect fields for each fixed n ≥ 2.
The object correspondence and the local second-translation theorem
continue to apply unchanged.
