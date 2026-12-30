# A covering-free reduction to arrow-rank-additive extensions

Date: 2026-10-14T23:10:05+09:00
Agent: OpenAI coding agent
Status: proved/agent; not independently audited or owner-checked

## Scope and remaining target

Let A=kQ/I be a representation-finite string algebra over any field, with
an admissible monomial ideal I. All words and all relations below refer to
this original presentation; repeated arrows and relations of arbitrary
length are allowed. A trivial string is a nonzero vertex simple.

For a set S of strings modulo inversion write C=add{M(w):w in S}, including
isomorphism and direct-summand closure. Call a short exact sequence

    0 → U → E → V → 0                                      (1)

**arrow-rank-additive** if, for every arrow a,

    rank E(a) = rank U(a) + rank V(a).                     (2)

This is a property of the whole sequence's three objects, not a condition
that the sequence split.

**Reduction theorem.** The following are equivalent:

1. C is extension-closed in mod A.
2. C is closed under arrow-rank-additive extensions and S is closed under
   every admissible elementary arrow join.

The implication 1⇒2 is immediate. The proof of 2⇒1 below is covering-free.
It does not assume local overlap closure suffices for rank-additive
extension closure.

In particular, the current full local-closure goal reduces to proving:

> If S is closed under admissible arrow joins and both middles of every
> admissible overlap, then it is closed under arrow-rank-additive extensions.

This remaining implication is **open in the present covering-free attack**.
An overlap-only version, or generation of rank-additive extension middles by
chains of overlaps with fixed endpoints, would be stronger sufficient
lemmas; neither is asserted or required as an additional goal obligation.

## 1. A nonnegative overlap-separating cost suffices

We first isolate the numerical reduction. Suppose that b is a real function
on the finite set of indecomposable strings with

    b(w)=0 for w in S,      b(w)≥1 for w outside S,         (3)

and that every admissible elementary overlap

    0 → M(x) → M(e)⊕M(f) → M(y) → 0

satisfies

    b(e)+b(f) ≤ b(x)+b(y).                                 (4)

Define, over all partitions obtained by cutting coefficient edges,

    F(w) = min Σ_i b(w_i).                                 (5)

The [cut-minimization lemma](2026-10-14-220427-covering-free-simplicity-by-cut-minimized-mesh-weights.md#3-cut-minimization-preserves-overlap-inequalities)
proves that F satisfies all overlap inequalities and all arrow inequalities.
Direct Butler–Ringel mesh formulas and the finite functor-defect argument
therefore make its additive extension to modules subadditive on every
short exact sequence. These inputs are covering-free, with their dependency
account in the cited note.

Every summand in (5) is nonnegative. Thus F(w)=0 precisely when w has a
partition into S-pieces. If S is arrow-closed, joining these pieces in
order shows w in S: every intermediate join is a substring of w and hence
satisfies all original relations. Conversely w in S has the zero-cost
uncut partition. Consequently

    F(w)=0 iff w in S;     F(w)≥1 otherwise.               (6)

For (1) with U,V in C, subadditivity gives

    0 ≤ F(E) ≤ F(U)+F(V)=0.

Each indecomposable summand of E has zero weight, so E belongs to C. This
argument handles decomposable endpoints directly.

The general separating-weight theorem cannot be applied to C at this
stage: that would assume the extension closure we are trying to prove.
The next construction instead applies it to a different, already
extension-closed image category under hypothesis 2.

## 2. Insert the image space of each arrow

Construct a bound quiver for an auxiliary algebra B as follows. For every
arrow a:s→t introduce a new vertex v_a and two arrows

    a_l:s→v_a,       a_r:v_a→t.

For each minimal monomial relation r=a_1 a_2 ... a_m of I, in traversal
order, impose the **interior relation**

    rho(r) = (a_1)_r (a_2)_l (a_2)_r ...
                         (a_(m-1))_l (a_(m-1))_r (a_m)_l = 0.   (7)

For m=2 this means simply (a_1)_r (a_2)_l=0. Let B be the quotient by
these relations. It is essential to impose the interior relation, rather
than only the full doubled path.

**B is again a representation-finite string algebra.** At an old vertex
the numbers of incoming and outgoing arrows are unchanged; a new vertex
has one of each. The allowed successors of a_r are precisely b_l for
which ab is nonzero in A, and there is at most one. The allowed predecessor
condition is dual. At a new vertex there is at most one possible successor
or predecessor automatically. Thus the special-biserial uniqueness
conditions hold, and the ideal is monomial with relations of length at
least two.

Let L be the maximum length of an A-string. A B-string whose endpoints
are old vertices traverses both half-arrows whenever it passes a new
vertex. Compressing these pairs gives an A-string: an occurrence of a
minimal relation r would produce rho(r) in the B-string. For an arbitrary
B-string, remove its first or last letter when its corresponding endpoint
is new. Apart from an isolated new-vertex trivial string, the remainder
has old endpoints and compresses as above. Hence every B-string has length
at most 2L+2. This also proves admissibility of the ideal (all sufficiently
long directed paths vanish). There are finitely many B-strings and no
bands, so the direct string-module classification gives representation
finiteness over k.

For an A-module X define JX by

    (JX)_v = X_v at old vertices,
    (JX)_(v_a) = im X(a),
    (JX)(a_l): X_s → im X(a) the corestriction,
    (JX)(a_r): im X(a) → X_t the inclusion.                (8)

Relation (7) holds because its composite is the restriction of
X(a_2)...X(a_m) to im X(a_1), with codomain im X(a_m). The original
relation X(r)=0 and surjectivity of X(a_1) onto its image imply that this
restriction is zero.

A module homomorphism induces the maps on arrow images, so J is an additive
functor. It is fully faithful: maps at old vertices determine the maps at
new vertices by the surjections in (8), and the two half-arrow squares are
equivalent to the original arrow square.

Its essential image D is precisely the full subcategory of B-modules in
which every a_l is surjective and every a_r is injective. Indeed, compress
such a module by setting X(a)=X(a_l)X(a_r). Its full doubled relation is
(a_1)_l rho(r) (a_m)_r, so it is an A-module, and the intermediate space
is canonically its arrow image. The two constructions are inverse up to
natural isomorphism. Both injectivity and surjectivity of a specified arrow
are preserved under extensions and direct summands. Thus D is extension-
and summand-closed in mod B.

For a string w, J M(w) is the string obtained by replacing each occurrence
of an arrow by its two half-arrows, and each inverse occurrence by their
reversed inverses. The image of an arrow matrix has one basis vector for
each occurrence, so this assertion includes repeated arrows. Alternatively,
full faithfulness and preservation of direct sums already show that J
preserves indecomposability and isomorphism classes.

This construction is **not a covering**. It inserts actual image spaces,
whose dimensions depend on X, and does not lift representations along a
quiver covering. No cycle is unwound or removed. In general J is not exact
for the ambient exact structure of mod A.

## 3. Exactly which short exact sequences J preserves

For an exact sequence (1), the induced sequence on arrow images

    0 → im U(a) → im E(a) → im V(a) → 0                   (9)

is injective on the left and surjective on the right. The first assertion
follows from injectivity of U_t→E_t. For the second, lift a source vector
in V_s to E_s and apply a. The sequence is a complex, and it is exact in
the middle precisely when (2) holds, by dimensions.

At old vertices the sequence is already exact. It follows that J takes
(1) to an exact B-sequence exactly when (1) is arrow-rank-additive.
Conversely every exact B-sequence whose endpoints are in D has middle in
D; compressing it at old vertices gives an exact A-sequence, and exactness
at the new vertices gives (2).

Consequently, if C is closed under arrow-rank-additive extensions, J(C)
is an additive, summand- and extension-closed subcategory of mod B. To see
summand closure, D is summand-closed and J is a fully faithful equivalence
onto D, so idempotent decompositions lift to C.

## 4. Construct the cost and conclude

Assume hypothesis 2. Since B is representation-finite and J(C) is now
known to be extension-closed, apply the general finite-type
[separating-weight theorem](../../enomoto-questions/notes/2026-09-14-083527-eno011-extension-closure-mesh-weights.md).
It supplies a nonnegative rational additive function omega on B-modules,
subadditive on every short exact sequence, with weight zero exactly on
J(C) and weight at least one on every indecomposable outside J(C).

Set

    b(M(w)) = omega(J M(w)).                              (10)

Full faithfulness and preservation of indecomposability give (3).
Every elementary overlap is arrow-rank-additive: in

    x=LmR, y=PmQ, e=LmQ, f=PmR,

the total number of occurrences of each arrow in x,y equals its total in
e,f, and an arrow's rank in a string is its number of occurrences. Thus J
preserves the overlap exact sequence, and omega gives (4).

Section 1 now proves that C is extension-closed in mod A. This proves the
reduction theorem over every field, with arbitrary monomial relation
lengths, repeated occurrences and arbitrary decomposable endpoints.

## Dependency boundary and canonical implications

The proof uses the already established covering-free cut-minimization
lemma, the general finite-type separating-weight theorem, and the direct
string-module classification. It does not use the older local-closure
proof, the covering-based elementary K0 theorem, simple-family recognition,
or an identification of degeneration order with extension order.

The result removes rank-increasing extensions from the outstanding local-
closure problem. It does **not** establish that overlap closure controls
arbitrary rank-additive extension classes. That is the remaining step;
checking an Ext basis or assuming that its linear combinations have the
same elementary middle types would leave a gap. This is partial progress,
not completion of the confirmed goal.

No computation supports this proof and no new data files are required.
Exploratory probes remain scratch diagnostics, separate from this argument.
