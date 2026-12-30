# A covering-free proof of string simplicity by cut-minimized mesh weights

Date: 2026-10-14T22:04:27+09:00
Agent: OpenAI coding agent
Status: proved/agent; constructing-agent proof, not independently audited or owner-checked.
Question: covering-free-string-proofs

## Theorem and scope

Let k be any field and let A=kQ/I be a finite-dimensional representation-finite
string algebra. Thus I is monomial, each vertex has at most two incoming and
two outgoing arrows, and an arrow has at most one nonzero immediate successor
and at most one nonzero immediate predecessor. There is no quadratic-relation
hypothesis. Let C⊆mod A be full, additive, isomorphism-, direct-summand- and
extension-closed. Let M(w)∈C be a string module.

**Theorem.** M(w) is simple in the inherited exact structure on C if and only
if no arrow cut of w has both pieces in C.

An arrow cut deletes one coefficient edge of the string, not all occurrences
of its arrow. Both resulting pieces are nonzero; a trivial word is a nonzero
vertex simple. Intrinsic simplicity means the nonexistence of an exact sequence

    0 → U → M(w) → V → 0

with nonzero U,V∈C. Words are identified with their inverses, but substring
occurrences are retained throughout the proof.

This is a full-scope alternative proof. It uses a general finite-type AR-weight
theorem, the direct Butler–Ringel description of string almost-split sequences,
and an elementary minimization over cuts. It uses no covering, covering-based
extension chain, or covering-dependent classification of extension-closed
subcategories. It does not prove or assume that a cut can preserve the endpoints
of a prescribed sequence. Jordan–Hölder, recognition of proposed simple families,
and monoid presentations are not conclusions or additional tasks here.

## 1. Two general finite-type numerical facts

A function on indecomposable isomorphism classes is extended additively to
all modules. Call such a function f **extension-subadditive** if

    f(E) ≤ f(U)+f(V)                                         (1)

for every short exact sequence 0→U→E→V→0. Values need not be nonnegative.

We use the following two facts for representation-finite Artin algebras.

**Mesh testing.** It suffices to check (1) on the ambient almost-split
sequences 0→τT→B_T→T→0, for nonprojective indecomposable T.

Here is the standard reason, also fixing the direction of the inequality.
For σ:0→U→E→V→0, the contravariant defect is

    F_σ = coker(Hom_A(−,E) → Hom_A(−,V)).

In the finite functor category it has nonnegative composition multiplicities
m_T and vanishes at projectives. The projective resolutions of the simple
functors, supplied by the almost-split sequences, give in split
indecomposable coordinates

    [U]+[V]−[E]
      = Σ_(T nonprojective) m_T ([τT]+[T]−[B_T]),   m_T≥0.   (2)

For completeness, Euler characteristics can be taken here because any
presentation Hom(−,X)→Hom(−,Y)→F→0 extends to a projective resolution of
length at most two using Hom(−,ker(X→Y)). The simple at a projective has
the corresponding rad P→P resolution; its coefficient in F_σ is zero.
Applying f to (2) proves mesh testing. This argument is algebraic over any
field and does not invoke geometric degeneration or a cover.

**Separating weight.** Since C is extension- and summand-closed, there is a
rational extension-subadditive function w such that, for indecomposable X,

    w(X)=0 if X∈C,       w(X)≥1 if X∉C.                     (3)

This is the existing general mesh-weight theorem, thread claim 1, not a
string-specific or covering-based input. Its complete argument is in
[Extension-closed supports are zero sets of nonnegative mesh weights](../../enomoto-questions/notes/2026-09-14-083527-eno011-extension-closure-mesh-weights.md),
Sections 1–5. The argument uses the finite Hom/mesh matrices, the algebraic
Artin Hom-order theorem, Fitting decomposition, and rational separation.
In particular, it does not identify degeneration order with extension order.
A dependency account is given in Section 7 below.

## 2. The only string almost-split shapes needed

Every almost-split sequence over a representation-finite string algebra is,
up to isomorphisms, inversion of words and duality, one of the following:

1. An **arrow sequence**: its indecomposable middle is obtained by joining
   the two endpoint strings across one arrow.
2. An **overlap sequence**: with occurrence notation

       x=LmR,   y=PmQ,   e=LmQ,   f=PmR,

   it has the form

       0 → M(x) → M(e)⊕M(f) → M(y) → 0.                    (4)

   The common word m is a nonzero string, possibly a vertex. It is a factor
   occurrence in x and a submodule occurrence in y. Equivalently, the
   boundary arrows point out of m in x and into m in y. At least one of
   L,P and at least one of R,Q is nonempty. All four words are valid for I.

For (4), the coefficient maps are diagonal and difference maps on m, and
the evident identity or zero maps off m. These give an exact sequence for
any such admissible overlap, not only an almost-split one. Thus every
extension-subadditive weight satisfies

    w(e)+w(f) ≤ w(x)+w(y).                                  (5)

These shapes follow from the direct Butler–Ringel construction; they are
not a classification of arbitrary binary extensions. The one-middle
canonical sequence is U(β)→N(β)→V(β), and deleting its displayed β-edge
recovers the endpoints. The two-middle formulas modify the two ends of
a word by adding hooks or removing cohooks: adding at both ends, adding
at one and removing at the other, and removing at both ends give precisely
the three boundary versions of (4). Their coefficient maps are the canonical
embeddings/projections with one minus sign. They remain valid with longer
monomial relations, because the hook/cohook construction uses valid strings
for the original ideal.

The direct source proof and its field scope are identified in Section 7.
There are no band modules in finite representation type, so no other type
of almost-split sequence is required.

## 3. Cut minimization preserves overlap inequalities

Let b be any real-valued function on the finite set of strings, constant
on inversion, which satisfies (5) for every admissible elementary overlap.
It need not satisfy arrow-sequence inequalities.

A **cut partition** of w is obtained by deleting any subset of its coefficient
edges. It consists of consecutive nonzero pieces w_1,…,w_r; the uncut
partition r=1 is allowed. Define

    F(w) = min { Σ_(i=1)^r b(w_i) : cut partitions of w }.   (6)

This is a finite minimum. It is invariant under word inversion and therefore
extends additively to modules. Two immediate properties are

    F(w) ≤ b(w),
    F(w) ≤ F(p)+F(q) whenever w has an arrow cut p|q.        (7)

**Cut-minimization lemma.** F satisfies every elementary overlap inequality

    F(e)+F(f) ≤ F(x)+F(y),                                  (8)

and every elementary arrow-sequence inequality. Consequently, by Section 2
and mesh testing, F is extension-subadditive on mod A.

The assertion for an arrow sequence is the second inequality in (7).
For overlaps, induct on dim M(x)+dim M(y). If both x and y have optimal
uncut partitions, then

    F(e)+F(f) ≤ b(e)+b(f) ≤ b(x)+b(y)=F(x)+F(y),

as required. Otherwise one endpoint has an optimal partition with an edge
cut. First suppose it is x, and choose such an edge, giving x=A|B. Optimality
and restriction of the partition give

    F(x)=F(A)+F(B).                                         (9)

We use the following elementary shortening of the overlap (4). It is the
local cut-propagation construction, now used with numerical costs rather
than selected supports.

- **Cut in the left arm L**, including the edge joining it to m.
  Write B=L′mR. The overlap of B with y has crossed words
  e′=L′mQ and f, and e=A|e′. If it is two-sided, induction gives

      F(e′)+F(f) ≤ F(B)+F(y).

  Its endpoint dimension sum is smaller, since the nonzero piece A was
  removed. If two-sidedness fails, necessarily L′=P=empty; then e′=y
  and f=B, so the same inequality is equality. Using (7) and (9) gives (8).

- **Cut in the right arm R**, including its joining edge from m.
  Write A=LmR′. The shortened overlap of A with y has crossed words
  e and f′=PmR′, while f=f′|B. Induction, or the identical degenerate
  equality when R′=Q=empty, gives

      F(e)+F(f′) ≤ F(A)+F(y).

  Again (7) and (9) give (8).

- **Cut inside m.** Write m=m_− a m_+, so A=Lm_− and B=m_+R.
  If the deleted coefficient edge points left to right, m_+ is a factor
  occurrence in B and a submodule occurrence in y. Their overlap has
  crossed words e′=m_+Q and f, and e=A|e′. Apply induction to B,y and
  use (7),(9). If the edge points right to left, overlap A with y along
  m_−. Its crossed words are e and f′=Pm_−, and f=f′|B. Apply induction
  to A,y and use (7),(9).

In the last case the new overlap is two-sided: y has the arm containing
the deleted edge, and the other side has an arm from the original two-sided
overlap. If the optimal cut is in y rather than x, apply the same argument
after vector-space duality. The inequality is symmetric in the two endpoints,
and duality preserves the cut partitions and their costs.

All new crossed words are original middle words or their subwords. Thus
there is no unproved validity test for a longer relation. Every shortening
removes at least one coefficient vertex from one endpoint, so the induction
terminates. Occurrences, not arrow labels, specify the cuts and overlaps;
repetitions and coincident module isomorphism classes cause no exception.
This proves the lemma.

## 4. Penalize each piece by a small constant

Let D be the largest dimension of an indecomposable A-module. It is finite,
and every string has at most D coefficient vertices. Set

    ε = 1/(D+1),       b(x)=w(M(x))−ε.                     (10)

Since an overlap has two nonzero indecomposables on each side, subtracting
ε from each indecomposable preserves its inequality:

    b(e)+b(f) ≤ b(x)+b(y).

No arrow inequality for b is asserted or needed. Apply the cut-minimization
lemma to obtain the extension-subadditive function F from (6).

For a selected indecomposable X=M(x)∈C, the uncut partition has cost −ε.
Hence

    F(X) ≤ −ε.                                             (11)

A partition with at least one unselected piece has cost at least

    1−rε ≥ 1−Dε = ε > 0,                                  (12)

because w is nonnegative everywhere and ≥1 on every unselected piece.
Thus a minimizing partition of a selected string uses only selected pieces.

If a selected string x is uncut in C, the only partition all of whose pieces
are selected is the uncut one. Indeed, if x_1,…,x_r were all selected with
r≥2, successively joining x_2,…,x_r across their original edges gives a
selected suffix, by extension closure. Each join is a valid substring of x
and an arrow extension. The first deleted edge would then be an allowed cut
of x into x_1 and that suffix. Consequently

    F(M(x))=−ε for every uncut selected string x.            (13)

For any nonzero U∈C, summand closure puts all its indecomposable summands
in C. By additivity and (11),

    F(U) ≤ −ε c(U) ≤ −ε,                                   (14)

where c(U) is its number of indecomposable summands with multiplicity.

## 5. Proof of the theorem

An allowed arrow cut gives a short exact sequence with its two nonzero pieces
as endpoints, in one order or the other according to the arrow direction.
It therefore makes M(w) nonsimple in C.

Conversely, suppose M(w) is selected and uncut, and suppose

    0 → U → M(w) → V → 0

is exact with nonzero U,V∈C. The constructed function F is extension-
subadditive, so (13) and (14) imply

    −ε = F(M(w)) ≤ F(U)+F(V) ≤ −2ε,

which is impossible since ε>0. Thus M(w) is intrinsically simple. ∎

The proof handles arbitrary endpoint direct sums directly. It needs neither
a binary-endpoint reduction nor a same-endpoints cut-extraction lemma.

## 6. Why this removes the earlier obstruction

The earlier matrix approach sought a literal cut among middles with the same
prescribed endpoints. Its general normalization step remained open; the
[endpoint-space reduction](2026-10-14-212052-arrow-defects-reduce-to-endpoint-spaces.md)
also showed that fixed coordinate subtraction need not produce a cut.
None of that stronger assertion is used here.

The only local cut manipulation is the shortening in Section 3, applied to
an elementary overlap. Global exact sequences are handled by linear mesh
inequalities, not by an elementary extension chain. The finite-cover argument
in the earlier full proof supplied such a chain; this proof replaces that
entire input by the general separating-weight theorem and mesh testing.

The previous [two-occurrence](2026-10-14-203527-covering-free-cuts-with-two-arrow-occurrences.md)
and [arrow-zero-endpoint](2026-10-14-210107-many-occurrence-cuts-with-an-arrow-zero-endpoint.md)
proofs remain stronger in their endpoint-preserving conclusions, but are not
dependencies of this full-scope simplicity proof.

## 7. Covering-free dependency and source account

1. **General mesh separation.** Thread claim 1 and its linked
   [proof](../../enomoto-questions/notes/2026-09-14-083527-eno011-extension-closure-mesh-weights.md)
   give (3) for any representation-finite Artin algebra. The proof uses:
   the finite representable-functor Hom/mesh identities; Smalø's algebraic
   Hom-order theorem, producing 0→Z→Z⊕M→N→0; Fitting decomposition and
   nilpotent unfolding to put M in an extension- and summand-closed category
   containing N; and Farkas separation. Section 5 of that note supplies the
   full Artin Hom-order argument with source typographical reversals corrected.
   None of these steps uses a covering. This remains an existing proved/agent
   dependency, not newly owner-checked or independently audited here.

2. **String classification and canonical meshes.** M. C. R. Butler and
   C. M. Ringel, *Auslander-Reiten sequences with few middle terms and
   applications to string algebras*, Communications in Algebra 15(1–2)
   (1987), 145–179. Section 3 gives the direct construction. Printed p.147
   explicitly distinguishes the covering method from the Gelfand–Ponomarev
   functorial method which the paper develops. Printed pp.161–163 give the
   string/band classification and the subspace-functor method; pp.164–170
   construct the canonical irreducible maps; pp.170–172 display the
   one-middle and four hook/cohook canonical sequences and prove that they
   are the almost-split sequences. Printed p.174 identifies all one-middle
   string sequences with the displayed arrow sequences.

   The proof used is this direct Section 3 proof, not the alternative
   covering results credited there. Its classification is formulated using
   arbitrary indecomposable automorphisms of k-vector spaces (not just
   scalar band parameters), and the string formulas work over any field.
   The later account in Brüstle–Douville–Mousavand–Thomas–Yıldırım,
   arXiv:1707.07665v2, sets an arbitrary field at source line 205 and states
   the general-string hook/cohook translation at lines 341–414; it is an
   additional field/scope locator, not a gentle-only replacement for the
   original canonical-sequence formulas.

   The local source is the Benson PDF
   `maths-papers/br/butler-ringel/Auslander-Reiten-sequences-with-few-middle-terms-and-applications-to-string-algebras.pdf`.
   Reusable text: `references/derived/text/butler-ringel-few-middle-terms-core.txt`.
   The load-bearing canonical formulas on PDF pages 26–28 (printed 170–172)
   were checked in rendered page images under
   `references/derived/pages/butler-ringel-direct-mesh-scope/`.
   The original path convention is opposite to traversal order; inversion
   and reversal translate the displayed words, not their sequence shapes.

3. **Local shortening.** Section 3 supplies the full cost version. Its
   occurrence-level combinatorics is the local lemma in Section 2 of the
   [earlier cut-propagation note](2026-10-03-000616-cut-propagation-and-string-simples.md),
   not that note's covering-based global chain. The new induction applies
   only smaller admissible overlaps and literal substring cuts. It neither
   assumes nor derives a presentation of all extensions by local moves.

No computational observation is an input. All-field scope comes from the
algebraic mesh theorem and the field-independent string formulas. Longer
relations are respected because every newly introduced word is already a
middle word or its substring. Arbitrarily repeated arrows are retained as
separate coefficient occurrences. This is an alternative proof of a theorem
already recorded in the repository; no literature-novelty claim is made.

## Canonical implications

- The confirmed full-scope covering-free simplicity goal is fulfilled at
  proved/agent, without an independent mathematical audit or owner check.
- Add this proof as alternative evidence for the simplicity part of claim 20;
  its Jordan–Hölder assertions and their earlier proof dependencies are unchanged.
- Retire `covering-free-string-proofs` as answered and update the present-facing
  map. Do not add the unresolved stronger endpoint-preserving extraction
  statement to the owner's obligations or start another investigation.
- No manuscript edit, separate closure classification, or monoid presentation
  is part of this checkpoint.
