# Binary extension implications and their Hom-hammock construction

Date: 2026-09-15T22:27:57+09:00
Agent: /root
Status: proved/agent; computational checks have only the finite scope below

The owner requested structural progress beyond applying general algorithms
to the mesh-weight inequalities. The result is a restriction on implication
arity, proved categorically without those inequalities, together with a
construction from pairs of Hom hammocks. No claim of literature novelty is
made.

## 1. Main statements

**Binary detection theorem.** Let A be any Artin algebra over a commutative
Artin ring R, and let C be a full additive summand-closed subcategory of
finite left A-modules. Then C is extension-closed if and only if the middle
term of every short exact sequence with indecomposable end terms in C
belongs to C. The two end terms may be isomorphic. Representation finiteness
is not needed for this assertion.

Consequently, if A has n indecomposable isomorphism classes, its extension-
and-summand closure has an implication basis with premises of size at most
two: for every unordered pair U,V, allowing U=V, take

    {U,V} → all indecomposable summands of middle terms
            of extensions in either direction between U and V.       (1)

There are at most n(n+1)/2 rules when conclusions are grouped, and at most
n²(n+1)/2 single-target rules. These are bounds on a complete presentation,
not on all inclusion-minimal premises and not on the number of subcategories.
The presentation need not be logically irredundant.

**AR construction theorem.** For representation-finite Artin A, let
H_(T,X)=length_R Hom_A(T,X)/length_R(End_A(T)/rad End_A(T)), and let P be
the projective vertices. For each unordered pair U,V, form the finite set

    F(U,V) = {m∈N^n : Hm≤h_U+h_V,
                       (Hm)_p=(h_U+h_V)_p for every p∈P},             (2)

where h_X is the X-column of H. Then the rules

    {U,V} → ⋃_{m∈F(U,V)} supp(m)                                    (3)

also form a complete binary implication basis. H is computed by the
finite AR ladder recursion, retaining the actual valuation multiplicities.
The construction enumerates bounded nonnegative module multiplicities and
compares their Hom hammocks; it uses no weight feasibility, circuit
enumeration or Fourier–Motzkin elimination.

## 2. A strict measure for splitting an extension

Write [X,Y]=length_R Hom_A(X,Y). If

    0 → L → E → N → 0

is nonsplit, put Q=L⊕N. Left exactness in each Hom variable gives

    [T,E]≤[T,Q],       [E,T]≤[Q,T]     for every T.                    (4)

The second inequality is strict at T=L: surjectivity of
Hom_A(E,L)→End_A(L) would split the injection. Since L is a summand of Q,

    [Q,Q] > [E,Q] ≥ [E,E].                                           (5)

Moreover the strict increase remains after adding any common summand W:
expand both endomorphism lengths, use (4) on the two cross terms, and use
(5) on the E,Q terms. Thus

    length_R End_A(E⊕W) < length_R End_A(Q⊕W).                       (6)

These are algebraic length inequalities; no orbit geometry or equality of
Hom and extension orders is invoked.

## 3. Proof of binary detection

Suppose C is not extension-closed. Among all sequences

    0 → U → E → V → 0,       U,V∈C, E∉C,                            (7)

first minimize length_R E, then minimize length_R End_A(U⊕V).
These are nonnegative integers, so a choice exists. The sequence is
nonsplit and both end terms are nonzero.

Suppose U=U₁⊕U₂ with U₁,U₂ nonzero. Set E₁=E/U₂. There are exact
sequences

    0 → U₁ → E₁ → V → 0,
    0 → U₂ → E  → E₁ → 0.                                          (8)

The first has smaller middle length than (7), so E₁∈C by the first
minimality choice. If this first sequence is nonsplit, (6) with common
summand U₂ gives

    length_R End_A(U₂⊕E₁) < length_R End_A(U₁⊕U₂⊕V).

The second sequence in (8) is therefore a counterexample contradicting
the second minimality choice.

If the first sequence splits, write the class of (7) under

    Ext¹_A(V,U₁⊕U₂)=Ext¹_A(V,U₁)⊕Ext¹_A(V,U₂).

Its first component is zero. Hence E≅U₁⊕E₂ for an extension
0→U₂→E₂→V→0. Its middle length is smaller, so E₂∈C, and then E∈C,
again a contradiction. Thus U is indecomposable.

For completeness the other endpoint is handled as follows. If V=V₁⊕V₂,
let E₁ be the inverse image of V₁ in E. The two sequences are

    0 → U  → E₁ → V₁ → 0,
    0 → E₁ → E  → V₂ → 0.

Again E₁∈C by smaller length. If the first sequence is nonsplit,
End_A(E₁⊕V₂) has smaller R-length than End_A(U⊕V₁⊕V₂), contrary to
the second minimality choice. If it splits, additivity in the first Ext
variable gives E≅V₁⊕E₂ with 0→U→E₂→V₂→0; smaller middle length
puts E₂ and then E in C. Thus V is indecomposable as well.

We have proved that every failure of extension closure has a witness with
indecomposable end terms in the original C. The converse is immediate.
This proves the theorem and completeness of (1). In particular, starting
from any support and repeatedly applying the pair rules obtains precisely
its extension-and-summand closure.

## 4. Why the Hom-hammock rules are valid and complete

We use the algebraic Hom-order result already proved and source-audited in
[Sections 1–2 and 5 of the module mesh note](../../enomoto-questions/notes/2026-09-14-083527-eno011-extension-closure-mesh-weights.md):
if M,N have equal ordinary K₀ classes and H[M]≤H[N], every extension-
and-summand-closed subcategory containing N also contains M. This is the
Hom-order input preceding the weight theorem, not its separation argument.

More explicitly, the Artin Hom-order theorem supplies
0→Z→Z⊕M→N→0. Fitting decomposition removes the invertible component of
the Z-endomorphism. Iterating the remaining nilpotent map realizes Z as a
summand of an iterated extension of N. Thus Z, and then M, belong to the
subcategory. The linked note supplies the complete argument in Artin scope.
No assertion that Hom order equals extension order is used; those orders
can differ in finite representation type.

Equality in all projective rows of (2) is exactly equality of ordinary K₀
classes. Indeed Hom_A(P,−) is exact and its normalized length on a simple
is 1 for the simple corresponding to P and 0 otherwise. Thus, for
M=⊕X X^m_X and N=U⊕V, every m in (2) gives a valid rule in (3).

Conversely, every actual extension of U and V has its middle multiplicity
vector in (2), by left exactness of Hom and exactness at projectives.
Therefore (3) contains every conclusion needed by (1). A support satisfying
(3) is extension-closed by binary detection; every extension-closed support
satisfies (3) by the Hom-order argument. This proves completeness.

The rules (3) may include more one-step conclusions than (1), and a Hom
comparison is not claimed to realize one short exact sequence with those
end terms. Only validity of the resulting support implication is required.

## 5. Finite construction and the τ-category connection

For each indecomposable X the recorded finite module ladder recursion is

    r₀=e_X,   r₁=θe_X,
    r_(i+1)=(θr_i−τr_(i−1))_+,      h_X=Σ_i r_i.

Here θ includes the projective boundary θP=[rad P], and τP=0.
Nilpotence makes the recursion terminate. With the normalized conventions
above, the resulting H satisfies H(I−θ+τ)=I. The maintained ladder
implementation is reused in the experiment; the inverse identity is checked
as an additional integer consistency test.

For an explicit bound, let λ_X=Σ_{p∈P} H_(p,X). Every λ_X is a positive
integer. Any vector in F(U,V) satisfies

    Σ_X λ_X m_X = λ_U+λ_V,
    0≤m_X≤floor((λ_U+λ_V)/λ_X).                                    (9)

Thus enumerate this finite box (or its composition-vector slice), retain
vectors satisfying (2), and union their supports. The implementation prunes
earlier by residual Hom coordinates. This is a bounded enumeration of
possible module decompositions with the composition factors of U⊕V.
It is not a search for arbitrary rational mesh weights.

Group all conclusions for each unordered pair, remove conclusions already
in the premise, and omit empty rules. To close a support, apply the remaining
rules until no vertex is added. There are at most n strict enlargement
rounds. Recognition after the table has been built is a scan of at most
n(n+1)/2 grouped rules. Construction time is not asserted to be polynomial:
the bounded multiplicity enumeration can be large.

This gives an explicit finite binary relation with a set of outputs, or
equivalently a directed implication hypergraph whose premises have size at
most two. Its closed vertex subsets are precisely the desired subcategories,
and inclusion of subsets gives their inclusion poset.

## 6. What the arity statement does and does not say

The theorem bounds the premises in a generating basis, allowing repeated
application. It does not bound the size of all minimal premises when one
insists on detecting a consequence directly from the original set.

For example, in representations of 1→2→3, write Lᵢⱼ for the interval
module on i,…,j. The valid rules

    {S₁,S₂} → L₁₂,       {L₁₂,S₃} → L₁₃

derive {S₁,S₂,S₃}→L₁₃. The three-element premise is minimal for its
target, but it is unnecessary in a generating basis. Thus the earlier
signed-circuit description of all minimal premises remains useful and is
compatible with a polynomial-size binary presentation.

The new conclusion is the binary reduction and resulting bound on the size
of a presentation. It does not follow for an arbitrary closure system merely
from being given a finite rational inequality description.

## 7. Verification and literature position

The [finite verification report](../../../results/extension-closed-subcategories/binary-hammock-implications.md)
covers all 4,240 supports in the four existing certified graphs: local length
four, inward A₃, the two-cycle truncated at length three, and inward D₄.
Construction admitted 180 multiplicity vectors across 130 unordered pairs;
44 pairs supplied nontrivial rules. Their iterative closures agree both with
the preserved closure certificates and with forward chaining on the
preserved actual indecomposable-end extension tables. No new QPA operation
or weight-solver call is made by this experiment. This is finite verification,
not a proof of the unrestricted binary theorem.

The local catalog was checked before a focused public literature search.
Bongartz, *On Degenerations and Extensions of Finite Dimensional Modules*,
Adv. Math. 121 (1996), 245–287,
[DOI 10.1006/aima.1996.0053](https://doi.org/10.1006/aima.1996.0053),
Lemma 4.3, printed p.260, uses a related pushout argument for minimal
degenerations under an additional equality of Hom and extension orders.
The existing derivative is
`references/derived/text/bongartz-degenerations-extensions.txt`, lines
797–839. That result is context, not a substitute for Section 3: our
minimal-counterexample proof does not assume those orders coincide and
uses R-lengths over an arbitrary commutative Artin base. The proof here is
self-contained; no novelty or exhaustive literature claim is made.
The Artin Hom-order and degeneration-openness inputs for Section 4 retain
the exact source audit and scope of the earlier linked note.

## 8. Remaining boundary

The proof uses the ambient module length and short-exact-sequence
pushouts/pullbacks. It does not establish binary detection for general
finite extriangulated or triangulated categories. In the module setting,
the remaining τ-combinatorial question is whether one can construct the
pair-output table by a direct local recursion without enumerating the
bounded middle-term multiplicity vectors. A smallest or preferred
irredundant basis is also not asserted.

## Canonical implications

Add the binary detection and Hom-hammock basis as an independently useful
claim. Retain the weight, circuit, embedded extriangulated and triangulated
claims in their original scopes. Replace the former open module premise-
arity boundary with the proved/agent binary theorem. Record the owner's
explicit exclusion of generic weight-solving algorithms as new progress.
