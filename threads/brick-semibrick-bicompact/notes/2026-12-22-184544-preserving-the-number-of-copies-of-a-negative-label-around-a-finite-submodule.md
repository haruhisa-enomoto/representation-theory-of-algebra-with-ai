# Preserving the number of copies of a negative label around a finite submodule

Date: 2026-12-22T18:45:44+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be split, finite-dimensional and E-finite over a field k.
Fix a maximal interval I=[u,s] of tors A containing no functorially
finite class. Let W=s∩u^⊥ in finite modules. Write ℱ=s^⊥ in
all modules, f its finite part, N the negative labels at s,
i.e. the nonzero members of f with every proper quotient in s.
Use the [simultaneous labels](2026-12-22-063236-relative-simples-at-both-ends-of-a-wide-coatom.md)
in N which are also negative at u and Hom-orthogonal to W.
We always require this orthogonality when choosing a simultaneous
label below. Their dimensions are unbounded.

For a map z:S→Y with S finite and Y∈ℱ and for B∈N write

    m_B(z,Y) = min { h : z factors through B^h },

with ∞ if no such factorization exists. Put m(z,Y)=inf over B∈N.
For an inclusion we also write S for z. Then m_B(S,Y) counts
the least number of copies of B whose direct sum *inside Y*
contains S. The point is to give lower bounds that survive
infinite enlargement, even allowing an arbitrary change of B.

## Evaluation and the two coefficient spaces

By [joint evaluation in the split case](2026-12-22-003620-modules-as-unions-of-copies-of-one-sequence-of-bricks.md)
there is a monomorphism

    B⊗Hom(B,Y) → Y.                                             (1)

All tensors are over k. When z lands in this image it gives a
unique tensor in Hom(S,B)⊗Hom(B,Y), of rank m_B(z,Y).
Its support on each side is the span of the contractions
against linear forms on the other. In particular the support
on the right gives the smallest direct sum of copies as above.
For a tuple of maps into a product, the support on the left
is the sum of the supports on the left of its coordinates.
The assertion also holds for an infinite product because
Hom(S,B) is finite dimensional. A coordinate outside the
trace gives value ∞ on the product.

Given a subspace D⊆Hom(S,B), the condition that z belongs
to the image of D⊗Hom(B,Y) is linear. In a basis f₁,…,f_h
of D it is just liftability along the column f:S→B^h.
Whenever there is such a lift one has B^h/im f∈s, in fact
this holds independently of liftability. A map from B^h
to an object of ℱ killing f is zero by (1) and independence.
Use the finite torsion decomposition. More generally, if a
finite subspace of a sum of copies has full support on the
multiplicity space then the quotient by its A-span is in s,
by the same argument. For simultaneous B one can replace
s by u in this last assertion, using (1) at u.

## A finite stage tested on an infinite simple

Use the [pointed module](2026-12-22-023544-uniform-detection-and-algebras-of-operators-on-infinite-semibricks.md)
P(V)=P_s(V) on a finite V in f. Test on an infinite almost
torsion G at s with finite left Hom annihilator s. Take
the evaluation map of V to the product of G indexed by all
maps V→G. P(V) is the inverse image of the Gen s radical
modulo the image of V. Here V will be a sum of copies of
a negative label and evaluation is injective, by
[the common finite submodule list](2026-12-22-080217-the-least-definable-category-with-the-finite-submodules-of-an-infinite-brick.md).
We have P(V)∈ℱ, P(V)/V∈Gen s and P preserves finite sums.

For z:S→V, the value m_B(z,P(V)) is precisely that for
the tuple of **all** composites to G. In fact a lift of
the tuple along a column f as above lands inside P(V)
because B^h/im f∈s. Thus it is enough to test the support
using all the maps V→G. This number is independent of the
simple G by the pointed module theorem. For every map V→V′
the induced map P(V)→P(V′) preserves all existing
factorizations.

Two facts will be used.

* For V=U^a with U a negative label,

      m(V,P(V)) = a.                                           (2)

  Indeed the tensor of U→P(U) at B, if it exists, has
  positive rank. The tensor for the inclusion of V has a
  diagonal block for each copy, with ranks adding. B=U
  gives equality.
* For fixed simultaneous U and fixed h, **only finitely many**
  B admit even one nonzero z:S→U, with S arbitrary finite,
  satisfying m_B(z,P(U))≤h.

For the second fact, take an inclusion of B^b in P(U) with
1≤b≤h given by the right support and set L=U∩B^b. Thus
0≠L⊆U and B^b/L∈s by full support. Use the separator θ
of the simultaneous label theorem, strictly positive on nonzero
u, zero on W and strictly negative on nonzero f. Write
p(X)=−θ[X] for X∈f and |X|=dimₖ X. Since U+B^b is in f we have

    p(L) ≤ p(U)+b p(B).                                        (3)

Indeed this is just additivity and p(U+B^b)≥0. Every
proper nonzero L⊂U has p(L)>p(U) since U/L is nonzero
in u. For fixed U the gap is uniform by finitely many
composition vectors. As |B|→∞ one has p(B)→0. Thus for
large B necessarily U⊆B^b. Every map U→G then factors
through this one inclusion by extension to P(U). By (1)
the injection

    Hom(U,B)⊗Hom(B,G) ↪ Hom(U,G)

forces hom(U,B)≤b, since Hom(B,G)≠0 and the b components
of the inclusion suffice. This is impossible by the
[linear Hom bound](2026-12-22-080217-the-least-definable-category-with-the-finite-submodules-of-an-infinite-brick.md).
There are only finitely many bounded-size brick types.

## Many independent rows exclude all large B

Fix a simultaneous U and a positive integer a. Put V=U^a.
Let S⊆V be nonzero. Let U′ be another simultaneous label,
and take r maps q_i:V→U′ such that their ar components
U→U′ are linearly independent. Suppose that r≥c|U′|
for some c>0. Write q for their column, and put V′=(U′)^r.

**Estimate.** For fixed c>0 and h≥1, as |U′| tends to infinity
there is a bound on |B| for all B∈N with

    m_B(q|S,P(V′)) ≤ h.                                        (4)

The bound and the threshold for |U′| may be chosen independently
of S and the rows.

Indeed suppose (4) holds. Inside P(U′) take the successive
sums D_i of the supports on the right for q₁|S,…,q_i|S,
using D₀=0. These are spaces of maps B→P(U′).
Write m=dim D_r≤hr. The supports on the left of all rows
are contained in a common space of dimension ≤h by (4).
The r row restrictions are linearly independent, since (1)
for U even gives joint injectivity on the r copies of V.
They lie in a space of dimension at most hm, so m≥r/h.

View Z_i=B⊗D_i inside P(U′) and set L_i=Z_i∩U′.
Whenever D_i grows, L_i grows, since the new row lands in
U′ and its image is not contained in Z_{i−1}. Each increase
of dim D_i is at most h. Thus at least r/h² of the factors

    L_i/L_{i−1} ↪ B⊗(D_i/D_{i−1})

are nonzero. All are in f. Their total dimension is at most
|U′|, and by (3) their total p is at most

    p(U′)+m p(B) ≤ p(U′)+hr p(B).

For any integer M>2h²/c at least r/(2h²) nonzero factors
have dimension ≤M. Their p-values have a fixed positive
lower bound ε by finitely many possible classes. Hence

    ε/(2h²) ≤ p(U′)/r + h p(B),

proving the estimate by decay of p. This intersection
argument counts the factors of the intersections together.
An individual row may use a sum of copies of B without
meeting any one of the copies separately.
