# Unique directed runs exclude balanced opposed-cut diamonds

Date: 2026-11-08T20:44:56+09:00
Agent: OpenAI coding agent
Question: balanced-string-diamonds
Status: proved/agent; constructing-agent proof, not independently audited or owner-checked

## Theorems and conventions

Let A=kQ/I be a representation-finite string algebra over any field. Paths
are written in traversal order. A word is valid if adjacent letters are
composable, no adjacent letters cancel, and neither the word nor its inverse
contains a monomial relation. A letter has sign + if it is an arrow and − if
it is a formal inverse. A **run** is a maximal nonempty consecutive subword
whose letters all have the same sign. Thus a run is a directed path or the
inverse of one. Occurrences always retain their positions.

**Theorem 1.** Every nonempty valid word w contains a run r that has exactly
one occurrence in w up to inversion. The uniqueness counts all substring
occurrences of r and r⁻¹, including occurrences inside longer runs.

**Theorem 2.** A valid word over A has no balanced opposed-cut partition
diamond. This holds for arbitrary pieces, without assuming that they are
intrinsic simples or imposing an overlap condition.

Here a partition divides the coefficient vertices of a word into consecutive
nonempty intervals; the joining arrows are its cuts. A diamond consists of
two distinct such partitions of the same interval with no common internal
cut position. Its cuts are opposed when all cuts of one partition have
sign + and all cuts of the other have sign −. Balance means equality of
the multisets of piece words up to inversion, with trivial vertex words
allowed as pieces.

**Corollary.** Let C⊆mod A be full additive, summand- and extension-closed,
and let B be its intrinsic-simple strings. Then

    C has JHP  iff  B has no admissible simple overlap and
                    no occurrence graph G_B(w) has a directed diamond.

Thus the label-multiset comparison can be dropped from the established
criterion. The full scope includes arbitrary monomial relations and repeated
arrows, over every field.

Serves: the exact target of the
[full-resolution campaign](2026-11-08-202858-unlabelled-jhp-campaign-mandate.md).
Theorem 2 proves the stronger local assertion as well as settling the global
criterion through the existing labelled theorem.

## 1. Repetition of a run in the same orientation produces a band

The basic fact used throughout is the following. If a nonempty closed word
c is valid and its cyclic junction is reduced and changes sign, then every
power cⁿ is valid. No monomial relation or its inverse can cross a sign
change. All other subwords that could be relations already lie inside c.
Such powers give indecomposable string modules of unbounded dimension,
contrary to representation finiteness. Equivalently, the primitive cyclic
root of c is a band.

**Lemma.** A run r in a valid word w over A has no second occurrence in
the same displayed orientation anywhere in w.

**Proof.** Write w=x₁…x_N and let r=x_l…x_h be the given maximal run.

Suppose a second occurrence starts earlier, at i<l. Its first letter is
x_i=x_l. The word

    c=x_i…x_{l−1}

is closed, because the two equal signed letters start at the same vertex.
Since r is maximal and l>1, x_{l−1} and x_l have opposite signs. The cyclic
junction x_{l−1}x_i equals the valid adjacent pair x_{l−1}x_l in w.
Consequently c has a reduced sign-changing cyclic junction, giving the
contradiction above.

If instead the second occurrence ends later, at j>h, then x_j=x_h and

    c=x_{h+1}…x_j

is closed. Maximality gives opposite signs at x_h and x_{h+1}; these letters
exist because the second occurrence ends after h. The cyclic junction
x_jx_{h+1} is the valid pair x_hx_{h+1}. Again every power of c is valid.
These two cases cover every distinct occurrence. ∎

The argument uses the whole occurrence only to identify its first or last
letter. In particular, a second occurrence inside a longer run is excluded.

## 2. Proof of the unique-run theorem

Suppose, to the contrary, that every run of w has another occurrence up to
inversion. The preceding lemma excludes every same-orientation repetition.
Hence each run r has an occurrence of r⁻¹ elsewhere in w.

We first show that this occurrence is an entire maximal run. Let q be the
maximal run containing it. If q were strictly longer than r, the assumed
failure of uniqueness for q, together with the lemma, would supply an
occurrence of q⁻¹. Since q contains r⁻¹, this occurrence of q⁻¹ contains
r in its original orientation. The lemma forces that occurrence of r to
coincide with the original run r. But q⁻¹ is a longer constant-sign word
extending it, contradicting maximality of r. Thus q=r⁻¹ as whole runs.

Let

    w=r₁ r₂ … r_m

be its run decomposition. The r_i are distinct as oriented words, and their
set is closed under inversion. Form a directed graph D on this set of
oriented words. Include the edges

    r_i → r_{i+1}       and       r_{i+1}⁻¹ → r_i⁻¹

for every i<m. The first edges are the adjacent runs in w, and the second
are the adjacent runs in w⁻¹.

The graph D is acyclic. Indeed, a directed cycle would concatenate its run
labels into a nonempty closed word. Every junction, including the cyclic
one, is an adjacent-run junction in w or w⁻¹. It is therefore reduced and
changes sign. Each run is itself valid, so all powers of the resulting
closed word are valid. This again contradicts representation finiteness.
This step checks all monomial relations, not only relations of length two.

Now D has the two directed paths

    r₁, r₂, …, r_m
    r_m⁻¹, r_{m−1}⁻¹, …, r₁⁻¹.

Each visits every vertex exactly once: the run words are distinct and their
set is closed under inversion. A finite acyclic directed graph cannot have
two different orders of this kind. If two vertices appeared in opposite
orders, the two paths would give a directed path in each direction between
them. Thus the displayed orders agree, and

    r_i = r_{m+1−i}⁻¹    for every i.

If m is odd, the middle nonempty constant-sign run equals its inverse,
which is impossible. If m is even, the two middle runs are inverses and
cancel at their common boundary, contradicting reduction of w. This proves
Theorem 1. ∎

Only the existence of indecomposable string modules for arbitrarily long
valid words is used from representation theory. The construction of the
closed words and the checks at their cyclic junctions are entirely
combinatorial. In particular, no covering theorem is involved.

## 3. Balance preserves the unique directed occurrence

Suppose P and Q form a balanced opposed-cut diamond. Restrict the host
word to its endpoint interval and call the resulting word w. A zero-edge
word has no two distinct partitions, so w is nonempty. Interchange P and
Q if necessary so that their cuts have signs + and − respectively.

Choose the unique run r from Theorem 1. For any piece b, let N_r(b) be the
number of occurrences of r or r⁻¹ in b. This is an invariant of the piece
up to inversion. Balance gives

    sum_{b in P} N_r(b) = sum_{b in Q} N_r(b).

Exactly one partition can cut an edge of r, because r has constant sign
and the cut orientations are opposed. The other partition keeps r intact,
so its displayed sum is one. The same is therefore true of both sums:
neither partition cuts r.

Let b be the P-piece containing r, and match it with an equal unoriented
Q-piece b'. The matching carries r to an occurrence of r or r⁻¹ in b'.
Uniqueness forces the same occurrence interval in w. The matching cannot
reverse this interval, because a nonempty constant-sign word is not its
inverse. It therefore preserves its orientation and fixes its position.
Equality of the complete piece words then fixes the offsets of their
endpoints: b and b' occupy exactly the same coefficient interval.

If this interval is proper, at least one of its endpoints is a common
internal cut, forbidden in a diamond. If it is the whole word, both paths
are the same one-edge partition. Either case is a contradiction, proving
Theorem 2. ∎

The key count here uses occurrences of a directed word, rather than just
individual arrow counts. Its arrows need not be one-directional in the
host word. This is stronger than the earlier
[protected-substring obstruction](2026-11-08-202514-protected-substrings-and-balanced-diamonds.md).

## 4. The unlabelled JHP criterion

The [established structural theorem](2026-10-15-220928-simple-overlaps-and-opposed-cut-diamonds.md)
says that C has JHP exactly when there is no simple overlap and no
unbalanced diamond. It also says that, in the absence of simple overlaps,
every diamond has opposed cuts.

If C has JHP, there is no simple overlap. Any diamond would consequently
have opposed cuts, and Theorem 2 says it is unbalanced, contradicting JHP.
Thus no diamond exists. Conversely, absence of simple overlaps and of all
diamonds implies absence of the two obstructions in the labelled theorem,
so C has JHP. This proves the corollary.

No simplicity, extension closure or overlap assumption was needed in
Theorems 1 and 2. Those hypotheses enter only when applying the structural
JHP theorem. The result concerns individual diamonds; it does not assert
that every two distinct partitions with common intermediate cuts have
different total multisets.

## 5. Evidence and canonical implications

This is a symbolic proof, not a computational inference. The campaign used
disposable word probes and bounded SMT diagnostics to test possible stronger
lemmas. Some SMT runs timed out. None of those outputs is used in the proof
or promoted as an exhaustive verification. No `data/` files were produced.

The local catalog and bounded public searches described in the preceding
notes did not identify a settlement of the exact question. An additional
bounded search for the rank-one-path interpretation of a unique directed
occurrence supplied no load-bearing source. No literature-novelty assertion
is made. The new arguments above are attributed to the constructing agent;
the structural JHP theorem retains its existing provenance and evidence level.

Strengthen claim 20 to the unlabelled criterion and retire
`balanced-string-diamonds` as answered. The exact campaign target and its
stronger local no-balanced-diamond assertion are resolved at proved/agent.
The earlier notes remain valid partial results with their historical open
status; this note supplies the subsequent resolution. No manuscript edit
is included.

The three remaining live questions concern general simple recognition and
mutation. They were not pursued during this owner-selected campaign and
retain their earlier skip history. There are no parked retirement records
to reopen. Resolution of this specific campaign does not allocate another
question or start a further campaign.
