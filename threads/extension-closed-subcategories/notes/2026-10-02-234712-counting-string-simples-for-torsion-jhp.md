# Counting uncut strings decides Jordan–Hölder for torsion classes

Date: 2026-10-02T23:47:12+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.

For torsion and torsion-free classes of representation-finite string algebras,
the JHP test becomes a count: the number of uncut selected strings must equal
the number of quiver vertices used by the class. This combines the new
graph-map simplicity theorem with Enomoto's Grothendieck-group criterion.
The general counting principle is existing theory; the string test is the
application established here.

## 1. The combinatorial criterion

Let A=kQ/I be a representation-finite string algebra over any field, and
let C be a torsion class or a torsion-free class in mod A. Write S for its
indecomposable string support, with inverse words identified. Put

    B(S) = { w∈S : no arrow cut of w has both pieces in S },
    V(S) = { v∈Q₀ : some word in S visits v }.

Membership of a cut piece means membership of its isomorphism class;
trivial words are allowed pieces. Repeated occurrences are checked
separately when making cuts, but B(S) counts isomorphism classes once.

**Theorem.** The intrinsic simple objects of C are M(w), w∈B(S), and

    C has JHP  ⇔  |B(S)|=|V(S)|.

Always |B(S)|≥|V(S)|. Equivalently, JHP holds precisely when the vertex
dimension vectors of B(S) are linearly independent. When JHP holds,
these vectors form an integral basis of Z^{V(S)}.

For torsion-free classes, B(S) can alternatively be recognized by the
absence of a proper selected factor occurrence. For torsion classes,
use a proper selected submodule occurrence. The arrow-cut version is
uniform and requires just two support-membership tests at each cut.

## 2. The Grothendieck group of a torsion-free class

We include a direct proof of the group input to make clear why the right
side of the count is the ordinary vertex support. This step does not
require the algebra to be string or representation-finite.

Let F be a torsion-free class of finite-dimensional modules over a
finite-dimensional algebra A. Put B=A/ann(F). There is a finite direct
sum M of objects of F that is faithful as a B-module: successively
intersect annihilators until their intersection has stabilized at
ann(F); finite-dimensionality guarantees a finite choice.

In right-module conventions, if m₁,…,m_d span M over k, the map

    B → M^d,       b ↦ (m₁b,…,m_db)

is an injective B-module map. Thus B∈F by submodule closure. The same
argument uses the opposite convention for left modules. Every finite
B-module X consequently has a projective presentation

    0→K→P→X→0

with P,K∈F: P is a summand of a finite sum of copies of B, and K is
its submodule. Define χ(X)=[P]−[K]∈K₀(F).

Schanuel's lemma makes χ independent of the presentation, using only
split-sum relations in F. For a short exact sequence of B-modules,
choose projective presentations of its endpoints. The usual lifting
construction gives a presentation of the middle whose projective is
their direct sum and whose kernel is an extension of the endpoint
kernels. All three kernels lie in F, so χ is additive. Hence χ
defines K₀(mod B)→K₀(F). On objects of F the displayed sequence is
already exact in F, so χ is inverse to inclusion on Grothendieck groups.

Therefore inclusion identifies K₀(F) with K₀(mod B). For our split
basic string algebra A, the simple B-modules correspond precisely to
the vertices in V(S), and this identification is the ordinary dimension
vector map into Z^{V(S)}. A vertex is killed in B precisely when its
idempotent annihilates every module of F, that is, when it is absent
from V(S).

For a torsion class T, vector-space duality identifies its opposite
exact category with a torsion-free class over A^op. It preserves the
dimension vector and gives the same group conclusion for T.

## 3. Simples and the counting argument

The [graph-map theorem](2026-10-02-233947-simples-under-image-and-kernel-closure.md)
identifies B(S) with the intrinsic simples, with repeated arrows allowed.
Every object has a composition filtration: whenever it is not simple,
an admissible proper subobject and quotient have smaller ambient length.
Thus the simple classes generate K₀(C), and we have a surjection

    Z^{B(S)} → Z^{V(S)},   e_w ↦ dim M(w).

It follows that |B(S)|≥|V(S)|. If the two counts agree, this is a
surjection between free abelian groups of equal finite rank, hence an
isomorphism. The simple classes are therefore independent, which is
equivalent to JHP. Conversely, JHP makes the simple classes a basis
of K₀(C), so their number is |V(S)|.

The last equivalence is Enomoto's general theorem. An exact source is
[arXiv:1908.05446v3](https://arxiv.org/abs/1908.05446v3), local
`references/items/arxiv/1908.05446v3/source/arxiv-source.tex`,
lines 1135–1188 (`JHchar1.5` and `JHchar2`). Its torsion and torsion-free
applications and the equivalent support-τ-tilting count appear at
lines 1366–1397. Our argument supplies the intrinsic simples by words
and makes the support-vertex count explicit.

## 4. Unique composition length and an algorithm

Let D have rows indexed by V(S) and columns the dimension vectors of
the uncut strings. The same group identification gives a second test:

    C has unique composition length
    ⇔ there is λ∈Z^{V(S)} with Dᵀλ=1.

Indeed, unique composition length is additive along exact sequences,
so it induces a homomorphism K₀(C)→Z taking every intrinsic simple
to 1. Conversely, such a homomorphism evaluates on any composition
filtration as its number of factors. Rational solvability suffices:
the columns of D generate the full lattice Z^{V(S)}, so a rational
functional integral on every column is integral on that lattice.

Thus the procedure for a given torsion or torsion-free support is:

1. Mark all vertices visited by its words.
2. Retain exactly those words for which every arrow cut has at least
   one unselected piece.
3. Compare the two counts to decide JHP.
4. If unique composition length is also wanted, solve Dᵀλ=1.

No extension-space computation or Grothendieck-monoid presentation is
needed. Counting cuts uses a number of membership queries linear in the
total selected word length; this is a query bound, not a claim about
the cost of constructing or hashing all substrings.

The torsion or torsion-free hypothesis is essential to this proof. The
ordinary dimension vectors do not replace K₀(C) for an arbitrary
extension-closed support; the full campaign target remains open.

## Canonical implications

Strengthen the current image/kernel/cokernel simplicity entry by the
support-vertex JHP count and dimension-weight length criterion for its
torsion and torsion-free specializations. No additional catalog entry
is required for this application of the same simple classification.
