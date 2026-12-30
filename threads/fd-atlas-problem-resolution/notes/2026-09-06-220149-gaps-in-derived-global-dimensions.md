# Gaps in the global dimensions of a derived-equivalence class

Date: 2026-09-06T22:01:49+09:00
Agent: codex
Status: proved/agent; authoring-agent audit, not owner-checked

## Result and source question

Kalck's question, recorded as Question 13.40 on p. 247 of the December
2023 FD Atlas and frozen here as FDA23-044, asks whether every integer
between the global dimensions of two derived-equivalent algebras occurs
in their derived-equivalence class.

The answer is negative over C. There are two 25-dimensional gentle
algebras A and B, each with five simple modules, such that

    D^b(mod-A) ≃ D^b(mod-B),   gl.dim A = 4,   gl.dim B = 8,

but every finite-dimensional algebra C derived equivalent to A satisfies

    gl.dim C ∈ {4,6,8}.

In particular, neither 5 nor 7 occurs. Membership in the displayed set
is the assertion here; realization of 6 is unnecessary for the refutation
and is not asserted on the basis of the exploratory enumeration.

The endpoint algebras and their derived equivalence are due to Zhiyang Ni.
The new argument is the obstruction to interpolation across their entire
derived class. It combines a Cartan-matrix proof of closure of Ni's
presentation family with a parity theorem for global dimension. The
proof does not depend on a finite search.

## Presentations

Work with right modules and multiply paths in traversal order. Given two
total orders U and V on {1,...,n}, form a quiver with one arrow of color
a between consecutive entries of U and one arrow of color b between
consecutive entries of V. Distinct colored arrows remain distinct when
they have the same endpoints. Kill every composable two-arrow path
whose colors differ. Denote the resulting algebra by Λ(U,V).

It is finite dimensional and gentle: every nonzero positive-length path
has one color and lies on its corresponding ordered path. Its dimension is

    n + 2 binomial(n,2) = n².

Take

    U = (1,2,3,4,5),
    A = Λ(U,U),
    B = Λ(U,(5,1,2,3,4)).

Thus A has parallel arrows a_i,b_i:i→i+1, for 1≤i≤4, and relations
a_i b_(i+1)=b_i a_(i+1)=0, for 1≤i≤3. In B the a-arrows are unchanged,
whereas b_1:5→1, b_2:1→2, b_3:2→3, b_4:3→4; again precisely the
composable mixed-color pairs are zero.

## Global dimension from alternating paths

For an arrow a:i→j in a two-order algebra, the natural projective cover
e_jΛ→aΛ has kernel bΛ if there is an outgoing arrow b of the other
color at j, and has zero kernel otherwise. Indeed, a nonzero path from j
is killed by prefixing a exactly when its first arrow has the other
color. The same statement holds with the colors reversed.

The first syzygy of the simple at i is the direct sum of the arrow
ideals for arrows starting at i. It follows that the projective dimension
of that simple is the maximum number of arrows in an alternating path
starting at i. Here “alternating path” is a word of composable arrows
whose adjacent pairs are relations, not a nonzero element of Λ.
A closed alternating path gives infinite projective dimension.
Conversely, if there is no closed alternating path, the preceding
explicit syzygy recursion terminates, and global dimension is the
maximum length of an alternating path.

For A this maximum is 4. For B there is an alternating path using all
eight arrows:

    b_2 a_2 b_4 a_4 b_1 a_1 b_3 a_3.

These arrows form the whole nontrivial alternating chain, so gl.dim B=8.
The projective dimensions of the simples, in vertex order, are

    A: (4,3,2,1,0),       B: (8,7,6,5,4).

## A parity theorem for all two-order presentations

**Lemma.** If n≥2 and Λ(U,V) has finite global dimension, then

    n−1 ≤ gl.dim Λ(U,V) ≤ 2n−2,
    gl.dim Λ(U,V) ≡ n−1 (mod 2).

**Proof.** Close both ordered paths by adding the missing last-to-first
arrow of each color. Their successor permutations u and v are n-cycles.
On the set of 2n colored arrows in this completed quiver, alternating
continuation is a permutation F: the a-arrow starting at i is followed
by the b-arrow starting at u(i), and that b-arrow is followed by the
a-arrow starting at v(u(i)). Thus the cycles of F correspond to the
cycles of vu on the n a-arrows.

Write r for their number. Since both u and v are n-cycles, vu has sign
1. The sign formula for permutations therefore gives r≡n (mod 2).
The original algebra is recovered by deleting two colored arrows, one
of each color. Finite global dimension means that no cycle of F remains
uncut, by the syzygy calculation above. Hence r≤2.

If n is odd, r=1. The two deleted arrows have opposite colors and thus
occupy opposite parities on the alternating cycle. The two remaining
strings of arrows have even lengths, allowing a string of length zero.
If n is even, r=2. Each cycle must contain one deleted arrow. Since each
cycle is alternating and has even length, each remaining string has
odd length. In either case there are two strings, of total length
2n−2, and their lengths have parity n−1. Their maximum is the global
dimension. This proves the bounds and parity. ∎

For n=5, every finite global dimension in the whole presentation family
belongs to {4,6,8}.

## Why this controls every derived representative

The family Λ(U,V) is closed under derived equivalence, up to Morita
equivalence. This is observed in Ni's Remark `rmk`. Here is an independent
Cartan-matrix argument, avoiding the classification of Brauer graph
algebras used in that source.

Let C be a basic connected gentle algebra. Take its maximal nonzero
permitted paths and add trivial permitted threads at vertices having
only one occurrence. Counting occurrences rather than distinct paths,
every vertex occurs exactly twice in the resulting collection. This
is the usual augmented permitted-thread construction. Its elementary
local check uses the two incoming/two outgoing bounds and uniqueness
of permitted continuation: two incoming and two outgoing arrows pair
off into two visits; a single permitted passage receives one additional
trivial thread; a forbidden incoming-outgoing pair already gives two
visits. An isolated vertex receives two trivial occurrences.

Let E be its occurrence matrix: E_(p,i) is the number of occurrences of
vertex i on thread p. Every column of E has sum 2. Let H be the Cartan
matrix of C, with either consistent transpose convention. Then

    H + H^t = E^t E.                                      (1)

For distinct i,j, both sides count pairs of occurrences of i and j on
a common thread: their order supplies exactly one oriented subpath.
Every positive-length nonzero path belongs to a unique maximal thread.
On the diagonal, if m_(p,i) is the number of occurrences, the identity

    Σ_p m_(p,i)² = 2 + 2 Σ_p binomial(m_(p,i),2)

counts the trivial path twice and each nontrivial return path twice.
This proves (1), including threads that revisit a vertex.

For A=Λ(U,U), the Cartan matrix has diagonal entries 1, entries 2
strictly on one side of the diagonal, and zeros on the other. Hence

    H_A + H_A^t = 2 J_n,

where J_n is the all-ones matrix. Derived equivalence gives integral
unimodular congruence of Cartan matrices: apply the Euler form on
K^b(proj A) to the classes of the indecomposable summands of a tilting
complex. Thus, for any basic C derived equivalent to A, its symmetrized
Cartan matrix has rank 1 over Q and greatest common divisor of entries 2.
The gcd is preserved because the congruence and its inverse are integral.

Such a C is gentle by the derived-closure theorem of
Schröer--Zimmermann, also proved in Amiot--Plamondon--Schroll. From (1),
rank E=1. Its nonnegative columns, all of sum 2, are therefore identical.
Their common value is either 2 in one row, or 1 in each of two rows.
The former possibility gives E^t E=4J_n and is excluded by the gcd 2.
Consequently there are precisely two augmented permitted threads and
each visits each vertex once. For n≥2 neither is trivial. They are two
Hamiltonian paths; all mixed-color compositions are zero and all
same-color consecutive compositions are permitted. Hence C=Λ(U',V')
for two total orders U',V'.

Passing to a basic Morita representative changes neither global
dimension nor the derived category. Finiteness of global dimension is
preserved by derived equivalence. Thus the parity lemma covers every
finite-dimensional algebra derived equivalent to A, not just an
enumerated list of gentle presentations.

## Auditing the derived equivalence of the endpoints

Ni proves that Λ((1,...,n),(1,...,n)) and
Λ((1,...,n),(5,6,...,n,1,2,3,4)) are derived equivalent for n≥5.
Only n=5 is needed here. The following checks the numerical inputs to
the Amiot--Plamondon--Schroll classification independently in that case.

Both endpoints have the ribbon graph consisting of two vertices and
five edges, with cyclic order (1,2,3,4,5) at both vertices. It has one
boundary component and genus 2: the boundary permutation is the square
of a 5-cycle, and the graph Euler characteristic is 2−5=−3. Each
surface has two marked points of each color and no punctures. Its
boundary winding number is 4−2·5=−6.

Let γ_(ij) go along edge i and return along edge j. The local winding
count gives 0 when the two total orders agree on i,j, and ±2 when
they disagree. In particular every winding number is even. Identify
H_1(S,F_2) with

    V = {x∈F_2^5 : Σ_i x_i=0},

by sending γ_(ij) to the vector supported at i,j. The associated
quadratic forms satisfy

    q_A(x) = |supp x|/2 mod 2,
    q_B(x) = q_A(x) + x_5.

Indeed q(γ)=w(γ)/2+1. For A every pair has value 1. For B precisely
the pairs involving 5 have value 0. The intersection pairing is the
same, since the underlying ribbon graph is unchanged; the displayed
linear difference follows on a basis.

Each form has six zeros. For q_A these have weights 0 or 4. For q_B,
two zeros have x_5=0 (weights 0 and 4 on the other four coordinates),
and four have x_5=1 (one other nonzero coordinate). The forms on the
four-dimensional symplectic space therefore both have Arf invariant 1.
Equivalently, one may use Ni's explicit symplectic basis and obtain
the same value. Since −6≡2 mod 4, these equal Arf invariants, together
with the preceding topological and winding data, are exactly the
genus-at-least-two even-winding case of the classification theorem.
It follows that A and B are derived equivalent.

## Literature and locators

- Jan Schröer, *Atlas of Finite-Dimensional Algebras*, December 29,
  2023 snapshot, p. 247, Question 13.40. The attribution is a 2016
  private communication from Martin Kalck, not a separate paper.
- Zhiyang Ni, *Derived equivalent gentle algebras which are not
  tilting-cotilting equivalent*, arXiv:2608.22929v1, `main.tex`:
  lines 69–86 give conventions and presentations; 157–178 give
  derived closure and the endpoint equivalence; 180–224 give the
  surfaces and boundary winding; 226–339 give the parity and Arf
  calculations. This paper supplies the endpoints, not the assertion
  that their global dimensions fail interpolation.
- Claire Amiot, Pierre-Guy Plamondon, Sibylle Schroll, *A complete
  derived invariant for gentle algebras via winding numbers and Arf
  invariants*, arXiv:1904.02555v3, `FinalpaperArXiv3.tex`:
  lines 1581–1614 give the numerical criterion, 1620–1641 the quadratic
  form and Arf convention, and 1719–1746 derived closure of gentle
  algebras. The local winding count is also the one used in Ni's
  displayed equation `eq:winding number`.
- Sibylle Schroll, *Trivial Extensions of Gentle Algebras and Brauer
  Graph Algebras*, arXiv:1405.6419v3, `arxiv-source.tex`:
  lines 341–351 give unique maximal permitted paths for positive-length
  paths; lines 644–669 give the augmented-thread graph. Equation (1)
  above includes repeated occurrences explicitly and is proved here.

Version histories were checked on 2026-09-06. The Atlas forward-citation
lookup failed exact-title matching in both providers. Ni's forward
lookup completed Semantic Scholar and OpenAlex with zero citing works.
Focused searches for interpolation, gaps, global dimension, Kalck and
Ni found no matching resolution. These checks do not certify publication
novelty. Ni's endpoint construction and equivalence must be credited in
any later exposition.

## Computational evidence and proof audit

The initial screen ran all 120 second orders on five vertices over F_2
with QPA. Its exploratory quadratic-form statistic was not used as a
certificate of derived equivalence. The resulting parity observation
was replaced by the general proof above; no enumeration is needed to
exclude odd dimensions or unexamined representatives.

The durable [verifier](../../../experiments/fd-atlas-problem-resolution/verify_derived_global_dimension_gap.py)
checks the two endpoint presentations over Q and F_2 using QPA's
minimal projective resolutions. Its [result](../../../results/fd-atlas-problem-resolution/derived-global-dimension-gap.md)
records the command, engine and scope; the JSON certificate is
`data/fd-atlas-problem-resolution/derived-global-dimension-gap.json`.
The characteristic-zero and infinite-scope assertions rest on the proof.

The authoring-agent audit checked the zero-length alternating-string
case, both parities of n, projective-simple endpoints, repeated vertices
in permitted threads, the integral gcd obstruction, passage through
Morita equivalence, and the genus-two Arf convention. No owner or
independent proof audit is asserted.

## Canonical implications

- FDA23-044 is refuted over C at proved/agent evidence level.
- The union campaign has fourteen resolutions among eighteen
  allocations: nine positive and five negative.
- FDA23-045 remains open in general. The class in this note is bounded
  by 8, so its failure of interpolation does not refute bounded spread.
- The finite-global-dimension parity lemma and the Cartan closure
  argument are reusable independently of the chosen endpoints.
