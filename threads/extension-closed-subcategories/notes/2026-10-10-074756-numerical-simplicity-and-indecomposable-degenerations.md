# Numerical simplicity and indecomposable degenerations

Date: 2026-10-10T07:47:56+09:00
Agent: Codex /root
Status: proved/agent for the deductions; the general numerical criterion remains open.
Not independently audited or owner-checked. No novelty claim.
Question: binary-ar-simplicity

## Purpose and literature check

Serves: intrinsic simplicity from finite Auslander–Reiten data for arbitrary
representation-finite algebras, without specializing to a quiver family.
Success would extract a genuine cut from a stable degeneration sequence.
Failure would identify the missing categorical membership assertion.

The local catalog check located Zwara, *Degenerations for modules over
representation-finite algebras*, Proc. AMS 127 (1999), 1313–1322. Its
Theorem 2 gives equality of degeneration and extension orders when every
indecomposable has zero self-Ext. Its proof does not give that equality
without this hypothesis.

Focused public discovery then located Zwara, *Degenerations of
Finite-Dimensional Modules are Given by Extensions*, Compositio Math. 121
(2000), 205–218, DOI [10.1023/A:1001778532124](https://doi.org/10.1023/A:1001778532124).
Theorem 4, p.207, states that a minimal degeneration M < N is either an
extension-order step, or, after removing a common direct summand, has
indecomposable target. The setting is finite-dimensional left modules over
an algebraically closed field. This statement, not an assumption of
representation-directedness, is used below. The printed page was visually
checked. The original is saved at
`references/inbox/zwara-2000-degenerations-given-by-extensions.pdf`; the
repository-prepared text and page images have the matching basename under
`references/derived/`. This is a known theorem and the deduction below is
not claimed to be a new degeneration theorem.

## 1. The numerical question

Let A be a representation-finite algebra over an algebraically closed field
k, and C a full additive, summand- and extension-closed subcategory of finite
left modules. An intrinsic simple is a nonzero object with no sequence
0→L→X→R→0 in C having L,R nonzero. Write h_M(T)=dim_k Hom_A(T,M).
The proposed test declares an indecomposable X in C nonsimple if there are
nonzero indecomposables U,V in C with

    [X]=[U]+[V] in K₀(mod A),       h_X≤h_U+h_V.              (1)

Here the inequality runs over all ambient indecomposables. Necessity is
established by the binary-cut theorem. Sufficiency is still open in general;
it asks for some genuine cut of X, not necessarily one with endpoints U,V.

For modules of equal composition-factor class, Hom order equals degeneration
order in finite type. We write M≤deg N when the orbit of N belongs to the
closure of the orbit of M. The earlier stable-sequence argument implies

    N in C and M≤deg N  =>  M in C.                         (2)

## 2. Reduction to preservation of simplicity

**Proposition.** The numerical test (1) is correct for every indecomposable
of C if and only if the following property holds:

    If X,Y in C are indecomposable, X is intrinsically simple,
    and X≤deg Y, then Y is intrinsically simple.             (3)

It is enough in (3) to check minimal ambient degenerations between
indecomposables which both belong to C.

Proof. If (1) is correct and Y is nonsimple, its genuine binary cut gives
Y≤deg U⊕V with U,V nonzero indecomposables of C. Hence X satisfies (1)
and is nonsimple. This proves (3).

Conversely suppose X is simple but satisfies (1). Take a saturated finite
chain of degenerations from X to U⊕V. Such a chain exists because there
are only finitely many modules of a fixed dimension in finite representation
type. Every intermediate module is in C by (2). Let Y→N be the first
step whose target is decomposable. Its source Y and all previous terms are
indecomposable. Zwara's Theorem 4 forces Y <ext N: its alternative would
remove a common summand of the indecomposable Y, necessarily zero, and
would say that N is indecomposable. Minimality means the extension-order
chain has just one effective step. Thus N=L⊕R for a nontrivial exact
sequence 0→L→Y→R→0. Summand closure puts L,R in C, so Y is nonsimple.
This contradicts (3). If only minimal indecomposable steps are checked,
propagate simplicity along the earlier steps to get the same contradiction.

Equivalently, any false positive forces a minimal degeneration between two
indecomposables of C which changes an intrinsic simple into a nonsimple.
This is an equivalent-strength reformulation, not a resolution of (1). ∎

**Corollary (pointwise sufficient condition).** If an indecomposable X has
no proper degeneration to another indecomposable in C, then (1) correctly
tests simplicity of X. In particular, it suffices to check from the ambient
Hom table that no nonisomorphic indecomposable Y satisfies

    [Y]=[X],       h_X≤h_Y.

No cancellation or unique-length hypothesis on C is used. If the ambient
algebra has no proper degenerations with indecomposable source and target,
the numerical simplicity test holds for every C. This includes the known
zero-self-Ext situation of Zwara's 1999 Theorem 2.

## 3. What a minimal stable witness actually supplies

This part works over an Artin algebra. Suppose X is indecomposable,
N=U⊕V with U,V nonzero, and there is a stable sequence

    0→Z --(f,g)→ Z⊕X → N→0.                               (4)

Choose one with minimal ambient composition length of Z. Fitting
cancellation makes f nilpotent; a nonzero invertible part would contradict
minimality. Also Z is nonzero, since X is not isomorphic to N.

Set K=ker f. Then K is nonzero and g restricts to a monomorphism K→X.
This monomorphism is proper. Indeed, if it were an isomorphism, g would be
a split epimorphism. Write Z=K⊕Z₀ using its section. In the matrix of
(f,g), cancel the isomorphism from the domain summand K onto the target
summand X. The remaining sequence is

    0→Z₀→Z→N→0,       Z≅Z₀⊕X,

a stable witness with smaller stabilizer Z₀, a contradiction.
Consequently J=X/g(K) is nonzero, and the snake lemma gives

    0→K→X→N→coker f→0,
    0→K→X→J→0,       0→J→N→coker f→0.                     (5)

If N belongs to C, the established nilpotent-Fitting argument puts Z in C.
It does not put K or J in C. If X is intrinsically simple, at least one of
these two modules must be outside C. Thus a proper ambient cut is available
from every minimal stable witness; the unresolved step is membership of
both cut pieces in the extension-closed category. Nilpotence alone does
not justify kernel or image closure. In particular a false positive cannot
have a minimal witness with f=0: then K=Z and N≅Z⊕J put both pieces in C.

## Canonical implications

Strengthen claim 27 with the pointwise indecomposable-degeneration condition
in its algebraically closed finite-dimensional scope. Keep the general
question live. Its next action is now preservation of intrinsic simplicity
under minimal indecomposable degenerations, with (5) identifying what any
map-based proof must control. No new finite census is evidence for this
proposition, and no data output is produced for this question.
