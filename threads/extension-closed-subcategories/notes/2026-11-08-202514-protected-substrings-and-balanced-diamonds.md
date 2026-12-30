# Protected substrings and the remaining balanced-diamond gap

Date: 2026-11-08T20:25:14+09:00
Agent: OpenAI coding agent
Question: balanced-string-diamonds
Status: proved/agent for the two lemmas below; the requested unlabelled JHP
criterion remains open. Not independently audited or owner-checked.

## Scope and outcome

Serves: decide whether the labelled obstruction theorem for full additive,
summand- and extension-closed subcategories of representation-finite string
algebras can exclude every diamond, rather than only unbalanced diamonds.
The field is arbitrary and monomial relations may have arbitrary length.

The owner explicitly selected this question on 8 November 2026 and requested
its resolution. The present attempt does not resolve it. In particular, none
of the exploratory candidates supplies a finite-type JHP counterexample,
and no general band-extraction or smaller-unbalanced-diamond proof was found.
The two lemmas below isolate an additional obstruction and a precise way to
check the cyclic-seam issue. Neither is asserted to complete that missing proof.

Definitions of the occurrence graph, diamonds and opposed cuts are those of
the [two-obstruction theorem](2026-10-15-220928-simple-overlaps-and-opposed-cut-diamonds.md).
The [earlier investigation](2026-10-16-090226-balanced-diamonds-and-the-finite-type-boundary.md)
retains its two-factor exclusion and infinite-type boundary example.

## 1. A uniquely occurring protected substring rules out balance

Fix a displayed reduced word w. Call an arrow one-directional in w if it
occurs in w but its direct and inverse letters do not both occur. This is
a property of this word, not a global condition on the algebra.

**Lemma.** Suppose w contains a nonempty edge substring u such that:

1. every arrow used by u is one-directional in w; and
2. u has exactly one occurrence in w up to inversion, counting positions.

Then w has no balanced opposed partition diamond whose endpoint interval
is all of w. More generally, the same conclusion holds whenever u occurs
uniquely up to inversion and neither partition cuts an edge of u.

**Proof.** Let P and Q be the two partitions. For each arrow a, write
n_a(x) for the number of its direct or inverse occurrences in x, and
c_a(P) for its number of cut occurrences in P. Then

    n_a(w) = sum_{b in P} n_a(b) + c_a(P).

Balance therefore gives c_a(P)=c_a(Q). Since the two cut sets have opposed
orientations, a one-directional arrow cannot be cut on either side.
Consequently u lies entirely in a P-piece b.

Match this occurrence of b with an isomorphic Q-piece b'. A string
isomorphism identifies its word with the other word or its inverse, so it
carries the occurrence of u to an occurrence of u or its inverse in b'.
Uniqueness forces the same occurrence interval in w. This identification
cannot reverse that interval: a nonempty reduced edge word is not equal to
its inverse. For odd length such an equality would fix an inverse letter;
for even length it would force cancellation at the middle.

The matching thus preserves the order on that interval. Since it identifies
the complete words b and b', fixing this occurrence fixes their offsets,
and their full occurrence intervals coincide. A proper common piece gives
a common internal partition boundary. If it is the entire word, both
partitions consist of that one piece. Both alternatives contradict the
definition of a diamond. This proves both versions. ∎

The lemma applies to the endpoint subword of any proposed diamond. It does
not assert that every finite-type string has such a substring. That would
be a sufficient further statement, but no proof of it is supplied here.
The nonempty-edge requirement matters: reversal can fix a single coefficient
vertex without fixing the surrounding interval.

## 2. A finite graph that makes all cyclic seams explicit

The following elementary formulation separates the unresolved matching
argument from the validity of a proposed band.

Let A=kQ/I be a finite-dimensional string algebra. Construct a finite
directed graph T with one vertex for each signed arrow a or a^-1. Put an
edge x→y precisely when x and y have opposite signs and there is a nonempty
valid word r, all of whose letters have the sign of x, such that r starts
with x and r y is valid. Retain one such r as a witness for each edge.
The possible r are finite because I is admissible.

**Lemma.** T has a directed cycle if and only if the bound quiver admits a
band. In particular, T is acyclic for a representation-finite string algebra.

**Proof.** For a cycle x_1→x_2→…→x_m→x_1, choose its witnesses r_i and
form c=r_1…r_m. The endpoint condition for r_i x_{i+1} makes c closed.
Each r_i is valid. At every junction, including the cyclic junction, the
sign changes and the adjacent letters do not cancel, by the witness
condition. No monomial relation or its inverse crosses a sign change.
Thus every power of c is a valid reduced word, with no assumption that
the relations are quadratic. Taking its primitive cyclic root gives a band.

Conversely, a band is mixed, since arbitrarily long directed paths cannot
survive in a finite-dimensional algebra. Start it at a sign change and
decompose it into its maximal constant-sign runs r_1,…,r_m. Their first
letters give a closed directed walk in T, hence a directed cycle. The
finite-type consequence also follows directly from the arbitrarily long
string modules obtained from powers of c. ∎

This graph does not replace the missing mathematical step: one still has
to prove that balanced opposed partitions force a cycle in T. Merely
finding a repeated arrow or a closed reduced walk does not do so. In
particular, joining directed portions across a new seam without a witness
can introduce a longer zero-relation.

## 3. Literature check and exploratory work

The local catalog was queried for string-algebra sources. Bounded public
searches for balanced partitions, finite-type strings, repeated arrows and
band-free words did not identify a settlement of this precise question.
These are discovery checks, not a novelty or exhaustive literature claim.
The two lemmas above have direct arguments and use no newly imported theorem.

The existing presentation-level gluing probe was adapted in scratch. It
chooses piece lengths, permutations and inversions, identifies the letters
forced by a balanced matching, and tests the strictest monomial presentation
retaining the resulting word. Additional probes also allowed further arrow
and vertex identifications. The tested candidates produced no finite-type
example. This is heuristic search output, not a closed stratum or evidence
for a universal nonexistence claim; no finite-scope theorem is promoted.
The scripts remain under
`.research-scratch/extension-closed-subcategories/2026-11-08-balanced-diamonds/`.

The alternative global route also remains open: a balanced diamond might
force an unbalanced diamond on another word. The known infinite-type
example has that behavior, but a general reduction was not established.

## Canonical implications

Keep the balanced-diamond question open and retain the label comparison
in claim 20. Update its live question with the protected-substring obstruction
and the explicit transition-graph gap. Do not change the manuscript or
promote a resolution claim.

The other live questions were not worked on in this specifically directed
attempt; their earlier multi-run skip status remains. There are no parked
retirement records whose reopening condition was met. The live list still
covers general simple recognition and mutation in addition to string JHP;
this attempt supplies no new question in another territory area.

No QPA calculation or `data/` file was produced. Concurrent edits to
`CLAIMS.md` concern relative projectivity and are outside this checkpoint.
