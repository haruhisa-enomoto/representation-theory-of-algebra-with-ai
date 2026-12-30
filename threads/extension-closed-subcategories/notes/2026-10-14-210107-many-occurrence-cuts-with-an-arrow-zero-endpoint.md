# Many-occurrence cut extraction with an arrow-zero endpoint

Date: 2026-10-14T21:01:07+09:00
Agent: OpenAI coding agent
Status: proved/agent; constructing-agent proof, not independently audited or owner-checked.
Question: covering-free-string-proofs

## Target and scope

The confirmed goal is only a covering-free proof of the full intrinsic-simple
arrow-cut theorem. Extension-closure classification, Jordan–Hölder and monoid
presentations are not completion requirements or separate research targets.

This note advances the local cut-extraction route. Let A be a representation-
finite string algebra over any field and let

    0 → U → E=M(w) → V → 0                                  (1)

be exact. For an arrow a define

    δ_a = rank E(a) − rank U(a) − rank V(a).

**Theorem.** Suppose δ_a>0, all occurrences of the underlying arrow a in w
have the same orientation, and either U(a)=0 or V(a)=0. Then deleting one
occurrence of a gives strings p,q for which there is an exact sequence

    0 → U → M(p)⊕M(q) → V → 0.                              (2)

There is no bound on the number of occurrences or on relation lengths.
The endpoint modules in (2) are the original U,V. The proof uses no coverings
or covering-dependent closure theorem. For extension- and summand-closed C
containing U,V, it consequently supplies an allowed cut in C.

This is not the full goal: it imposes an arrow-zero endpoint and a common
orientation. The previous two-occurrence argument handles arbitrary endpoint
ranks but at most two occurrences.

## 1. The pointed-string comparison used below

At an endpoint to which an outgoing a can be attached, write λ for the
coordinate functional. Two such pointed strings have a graph map in at least
one direction preserving λ. Match their common initial segment when read
away from the endpoints. At the first difference, one continuation is direct
and the other inverse; the common segment is a quotient on one side and a
submodule on the other. If a word ends first, the remaining edge determines
the direction. Identity on the common segment and zero elsewhere gives the
map. This construction retains all occurrences and works with longer monomial
relations. It does not require that a be absent elsewhere in the strings.

We need the following directed version. Suppose

    P a T a

is a substring of a valid word, T has no a-occurrence, and its endpoints are
as displayed. Regard P,T as pointed at their ends immediately before a.
There is a graph map f:P→T with λ_T f=λ_P if either:

1. T contains an inverse letter; or
2. P contains no a-occurrence.

Here and below words are in traversal order, and the displayed a's are direct.
For a proof, suppose the required map does not exist and let d be the maximal
directed suffix of T. Comparison from the pointed ends forces P to contain d
as a suffix: stopping or diverging before the end of this inverse reading of d
would give exactly the map P→T.

If T contains an inverse letter, let e be its maximal directed prefix. The
closed word aT has all powers valid. Its only new directed run across a cyclic
join is d a e, which already occurs in P a T. No inverse run crosses the direct
letter a; all other runs and adjacent pairs occur in the given word. Thus every
original monomial relation is respected. These unbounded strings contradict
representation finiteness. This proves case 1, even when P itself contains a.

For case 2 only an entirely directed T remains. If P and T match to the end
of T, absence of a map P→T forces P to continue farther backwards by an
incoming edge. That edge must be a, by uniqueness of a nonzero predecessor
of the first edge of T. This contradicts the hypothesis on P. For a trivial
T use uniqueness of the predecessor of a in the valid path a². Equal pointed
words instead give an isomorphism. This proves case 2.

This is the same elementary comparison as Section 4 of the
[two-occurrence proof](2026-10-14-203527-covering-free-cuts-with-two-arrow-occurrences.md),
with explicit separation of the case in which the prefix may itself contain a.

## 2. A vector in the submodule selects the first occurrence to remove

First assume U(a)=0. Reverse the word if necessary so that all occurrences
are direct, and write

    w = C_0 a C_1 a ... a C_m,                              (3)

where the C_i are nonzero coefficient-path pieces with no occurrence of a.
The i-th a-edge, for 1≤i≤m, takes a coordinate vector x_i at the outgoing
endpoint of C_(i−1) to a coordinate vector y_i at the incoming endpoint of C_i.

Identify U with its image in E. Since δ_a>0 and U(a)=0, the subspace

    W = U_t ∩ im E(a)

is nonzero. Choose

    u = Σ_(i=1)^m α_i y_i ∈ W,      u≠0,

and let j be the first index with α_j≠0. We claim that either j=m or C_j
contains an inverse letter.

Indeed, if j<m and C_j were entirely directed, its path followed by the
next a would take y_j to y_(j+1). Every path acts on a string module by a
partial permutation matrix. Hence the nonzero coefficient α_j cannot cancel
against contributions from other y_i, and E(C_j a)u is nonzero. But u∈U,
U is a submodule, and U(a)=0; therefore U(C_j a)u=0, a contradiction. This
also handles a trivial C_j, for which the path before the next a is empty.

Let P be the whole prefix before the j-th a, including any earlier a-edges.
If j<m, Section 1 now gives a map

    f_(j+1): P → C_j

preserving the outgoing endpoint functional. For each subsequent adjacent
pair C_r,C_(r+1), Section 1 applies because both pieces have no a. Composing
these maps gives, for every i>j,

    f_i:P→C_(i−1),        λ_(i−1) f_i=λ_P.                 (4)

These are actual A-module maps. In particular, although P may contain a,
each target has zero a-action and f_i annihilates the image of P(a).
This observation is essential for the simultaneous change of basis below.

## 3. Modify one arrow map and eliminate the extra entries

Let λ_P now denote the coordinate functional of x_j on E_s, extended by
zero on the remaining coefficient positions. Since U(a)=0, U_s⊆ker E(a).
The arrow matrix of a string is a partial permutation matrix, so λ_P vanishes
on U_s. Set

    E'(a) = E(a) − u λ_P/α_j,

and keep every other arrow matrix unchanged. The correction vanishes on U_s
and has image in U_t. Thus the original vertex maps in (1) still intertwine
with the endpoint modules and remain vertexwise exact.

All a-columns except x_j are unchanged, while

    E'(a)x_j = −Σ_(i>j) (α_i/α_j)y_i.                      (5)

For j=m this simply deletes the last occurrence, proving the assertion.
Suppose j<m. Let F be the literal cut of E at that j-th edge. As a vector-space
decomposition use

    P ⊕ C_j ⊕ ... ⊕ C_m.

The internal matrices of these pieces form a block-diagonal A-module. For
suitable scalars, a block shear with off-diagonal entries f_i from (4) changes
(5) into zero without changing the remaining joining a-edges. Explicitly,
write c_i=−α_i/α_j and put

    g = 1 + Σ_(i>j) c_i f_i,

viewing each f_i as a block from P to C_(i−1). Its off-diagonal part has square
zero, so g is invertible. It commutes with every internal arrow matrix,
including all earlier a-edges in P. Every surviving joining a-edge has target
outside P, where g is the identity. Equation (4) says that its composition
with the corresponding block f_i is y_i λ_P. These identities give

    F(a) g_s = g_t E'(a),

and the same intertwining equation for every other arrow. Hence g:E'→F is an
isomorphism of quiver representations.

In particular E' satisfies all defining relations, because F is a direct sum
of valid substrings. This checks relations after proving the required
isomorphism; no arbitrary-matrix preservation assertion is being made.
Transporting the exact vertex maps through g gives (2).

For V(a)=0, apply the proved case to the vector-space dual sequence over
A^op. The dual word still has all a^op-occurrences in one orientation after
choosing its reading direction. Dualizing the resulting cut sequence proves
the other case and completes the theorem.

## 4. Remaining full-scope obstruction

For a nonsimple selected indecomposable string, arrow-rank counting always
supplies a positive δ_a. The direct two-occurrence proof handles any such
arrow occurring at most twice. The present argument also handles arbitrarily
many same-orientation occurrences when either endpoint a-map is zero.

What is not yet controlled is the general flag

    E(a)(U_s) ⊂ U_t∩im E(a)

when both endpoint a-maps are nonzero, and configurations with many mixed-
orientation occurrences. A general reduction to indecomposable endpoints is
available without coverings, but it only makes the total arrow-rank defect
one; it does not make either endpoint a-map zero. We must not assume that
extra step.

There is no inference here that every repeated arrow lies in one directed
run, or that the two-occurrence proof covers arbitrary longer relations.
Exploratory QPA checks examined both multi-run and mixed-orientation examples;
they are disposable scratch evidence, not an input to this proof or a durable
finite census.

## Canonical implications

Keep the full covering-free simplicity goal open. Add this direct many-
occurrence lemma as scoped supporting evidence, not a new catalog entry
subsumed by the already recorded full cut theorem. Narrow the current owner
direction and live question to the confirmed simplicity theorem alone;
closure, Jordan–Hölder and monoid presentations are not obligations of this goal.
