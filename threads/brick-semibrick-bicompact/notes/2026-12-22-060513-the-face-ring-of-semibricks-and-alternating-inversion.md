# The face ring of semibricks and alternating inversion

Date: 2026-12-22T06:05:13+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be any Artin algebra, P=P(mod A) the
[monoid with square-zero differential relations](2026-12-22-060107-a-commutative-monoid-of-semibricks-with-multiplicities.md),
and R a commutative coefficient ring. Use multiplicative notation
X_M for its basis in R[P]. It is indexed by finitely supported
multisets of bricks with Hom-orthogonal distinct members. Call such
an index p and write M_p for the indicated direct sum, S_p for
its support and W_p=Filt S_p. For p=0 take the empty support.

## Refinement of the simple factors

Declare p≤q if M_p has a filtration by exactly the multiset q.
Equivalently W_p⊆W_q and [M_p] in W_q is q. This is a partial
order by Jordan–Hölder and transitivity of refinement. For a fixed
p its **entire upper set is a finite lattice**. Indeed, for any M
with X_M=X_{M_p} the elements above p are exactly
[the supports Ω(M)](2026-12-22-060314-finite-semibrick-filtrations-of-one-module-and-a-homeomorphism.md), with multiplicities restored.
This follows since M and M_p belong to exactly the same wides and
have equal classes in each. Order in this upper set is just inclusion
of the corresponding wide subcategories. For two of them, in their
wide join every simple is used, since the simple factors of M in
the join must account for both sets of generators. Explicitly,
each of the two lists occurs in a filtration of M and hence is
contained in the Serre closure of M in the join. The join is
therefore in the upper set. For the meet, take the Serre closure
of M *in their intersection*. This is the greatest lower bound
in the upper set by the same filtration argument. The top consists
of the ordinary factors of M.

## A change of basis

For a wide W define an algebra map

    χ_W : R[P] → R[t_B : B simple in W]

by sending X_M to zero if M∉W, and otherwise to the monomial
of its W-composition factors. This is multiplicative by the face
property. Define elements Y_p by triangular inversion

    X_{M_p} = Σ_{q≥p} Y_q,           Y_p = Σ_{q≥p} μ(p,q) X_{M_q},    (1)

using the Möbius function of refinement. The sums are finite,
even when the number of bricks of some fixed length is infinite.

We have

    χ_W(Y_p) = t^p if S_p⊆sim W,    and 0 otherwise.                 (2)

Indeed in the first sum of (1) there is exactly one multiset on
sim W if M_p∈W, and none otherwise. Inversion proves the formula.
In particular the maps χ_W jointly separate elements, by evaluating
at W_p and taking the coefficient of t^p. They give the product law

    Y_p Y_q = Y_{p ⊔ q}     if S_p∪S_q is a semibrick,
            = 0             otherwise,                              (3)

with multiplicities added in the first line. Thus there is a
canonical isomorphism

    R[P] ≅ R[y_B : B a brick] /
             (y_B y_C : B≠C and there is a nonzero map either way).

It sends the variable y_B to Y_{ {B} } in R[P]. This is the
Stanley–Reisner ring of the semibrick complex, using polynomials
also in the infinite case. The original monoid basis element of
a module M is the sum of the monomials for *all* its semibrick
supports, each once and with the relative composition exponents.
For example, if B is a brick of length two with simple factors
U,V then Y_{ {B} }=X_B−X_U X_V.

There is also a presentation directly on the X_B. For each pair
of different nonorthogonal bricks replace X_B X_C by the product
of the variables in the normal form of B⊕C. These binomials
generate all relations, by strict decrease of the sum of squared
lengths and uniqueness of the surviving monomials. In particular
(3) describes an actual change of generators in the algebra.

The ordinary comultiplication Δ(X_M)=X_M⊗X_M becomes

    Δ(Y_p) = Σ_{q,r≥p,  q∧r=p in ↑p} Y_q ⊗ Y_r.                     (4)

Indeed the coefficient of (q,r) after expanding (1) is the sum
of μ(p,t) over t between p and q∧r in that lattice. In particular
all coefficients in (4) are zero or one. At characters sending
X_M to the membership indicator of W, multiplication induced by
Δ is intersection of wide subcategories. At the level of Y this
means that a list of simple factors in the intersection is
recovered from the two lists by the meet rule.

Over a field the ring is reduced. Its minimal primes are the
kernels of χ_{Filt S} for maximal semibricks S, including infinite
ones. Indeed the variables outside any prime form a semibrick,
and the ideal of the complementary variables is already prime.
Thus the Krull dimension is the supremum of the sizes of finite
semibricks, also in the infinite case. Noetherianity is equivalent
to brick-finiteness: infinitely many distinct variables give a
strict sequence of finitely generated ideals by (3).

## Alternating inversion detects E-finiteness

Now let A be finite dimensional over a field, with n ordinary
simples. Over ℤ, the following are equivalent.

1. A is E-finite.
2. In (1), for every p and q≥p,

       μ(p,q) = (−1)^{|S_q|−|S_p|}.                                (5)

3. No cover in this order has both support sizes equal to two.

In particular in E-finite type, taking the signed sum of *all*
semibrick filtrations of any module, one term per support, computes
the inverse transform. The sign only uses the **numbers of
different simple types**. Equation (5) is independent of the
multiplicities.

Here is the argument for 1⇒2. We extend the
[face description for bricks](2026-11-27-221900-factors-on-the-faces-of-a-brick-stability-wall.md)
to any module M=M_p and arbitrary fields. Use the polyhedral cone
of additive functions θ on composition classes satisfying

    θ(M)=0,                 θ(U)≤0 for U⊆M.

It is defined by finitely many classes. On the relative interior
of a face the actual subobjects giving equality are fixed. These
are exactly the subobjects in the θ-semistable category, since
their quotients are semistable too. Thus maximal chains compute
a fixed multiset q of simple factors in that category. The span
of their classes is the annihilator of the span of the face:
the annihilator is spanned by the active classes, and the simple
classes are differences along such a chain. Conversely the active
classes are sums of the simple classes.

Every q≥p arises, since in E-finite type every wide category is
a semistable category for some weight, by
[the fixed-algebra results](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md#2-the-finite-module-consequences).
Inclusion of faces reverses inclusion of the corresponding W_q,
by refining a chain of active submodules. Conversely inclusion
of the wide subcategories gives reverse inclusion of the spans
of the faces and hence of the faces themselves. The latter are
the intersections of their spans with the cone. Lastly the
classes of each semibrick are independent by Claim 9, so the
codimension of each face in the full weight space is |S_q|.
Thus ↑p is the opposite face lattice (nonempty faces) of this
polyhedral cone. Quotient out lineality. The usual Euler relation
for faces gives (5) on every interval. Equivalently, the proper
open interval of two faces differing in dimension by h≥2 is
the face poset of the boundary of a polytope of dimension h−1,
with the empty face omitted. Its reduced Euler characteristic
is (−1)^h. Covers have Möbius value −1.

This proves 1⇒2⇒3. If A is E-infinite take two strictly nested
rank-two wides by the [rank-two criterion](2026-12-22-051045-e-infinitude-in-a-wide-subcategory-on-two-simples.md).
Fix the larger W. Among its two-element semibricks generating
proper subcategories choose one minimizing the sum of the lengths
in W. Call the sum of its members M and take p with both exponents
one. Both simples of W must occur in M, since Filt of one simple
contains only one brick. Thus the W-list q is strictly above p.
An intermediate list must have at least two distinct members,
since its wide category contains the two bricks of p.
The sum of the W-lengths of two chosen intermediate simples is
at most the W-length of M. If the intermediate list has at least
three entries counted with multiplicity this inequality is strict.
If it has exactly two, refinement from p to it did not increase
the number of factors, so it equals p. In the strict case the two
chosen simples generate a proper subcategory of W, contradicting
minimality. Hence q covers p with equal support sizes. This proves
3⇒1.

For E-finite A the isomorphism is therefore an integral alternating
formula on the Grothendieck monoid of the category of opposite
pairs. It has dimension n over a field and has only one component
of dimension n, by uniqueness of the full-size semibrick. Finite
dimension alone does not prove Noetherianity. Bridging this gap
for these particular categories would settle Démonet.
