# DFI Conjecture4.7: constructing proof outline

Date: 2026-09-27. Lead constructing author: /root, with separately attributed
lemmas by /root/homological_candidates, /root/fresh_candidates and
/root/paper_candidates. No independent proof audit or lead recheck of their
arguments has been performed.

STATUS: CONDITIONAL; discontinued after the owner's September 27 pivot.
The no-incoming-D2 odd-tail case now has an ordinary-core proof, but its
composition with an opposite reflective endpoint has not been completed.
This is not a proof of the conjecture. The owner rejected this target as
too specific an algebra case and requested a broader structural target.

## Target and reduction

For n≥14 put R=C[[x,y]]/(y(x²+y^(n−2))). The target is that the finite global
dimensions of End_R(M), M≠0 maximal Cohen–Macaulay, are precisely1,...,5.
This is the recorded Doherty–Faber–Ingalls Conjecture4.7. Their Theorem4.6
already proves that every integer1,...,5 occurs. Thus it suffices to prove
that every finite global dimension is at most5. Multiplicities of
indecomposable summands may be removed by Morita equivalence.

If M has proper support, root/partial-support-reduction.md reduces its
endomorphism ring to a regular or type-A branch union. The identified
literature type-A theorem gives the stronger bound3. Hence suppose M has
full support and Λ=End_R(M) has finite global dimension.

## Induction in n

Use strong induction on n, with the corrected published DFI global-spectrum
bounds for D4,...,D13 as base cases. The paper constructing author proves
in papers/dfi-left-overring-reduction.md that, if M omits
{R,B,X1,Y1,N1}, its endomorphism ring is isomorphic to End_(R')(M') for a
CM module over a D_(n−2) curve. This follows through the shared overring
X2(D_n)≅X1(D_(n−2)), of type A_(n−5)∨L. Therefore the induction hypothesis
handles that configuration with no increase in dimension.

In particular, the stubborn physical-left DN endpoint with its first two
strip columns completely unselected satisfies these omissions and can be
removed by this induction. The remaining graph argument never requires a
new transfer for two stubborn CN/DN endpoints simultaneously.

## Relative kernel graph

Encode the indecomposable summands of M by a selected set S in the D_n
CM Auslander–Reiten graph. Include the formal zero vertex as selected and
ignore its recorded terms. For every unselected indecomposable V, take
the proper right-add(M) approximation given by the DFI ladder. Draw edges
from V to its unselected indecomposable kernel summands. Denote this finite
directed graph by K_S.

The independently constructing author of
homological/dfi-resolution-interface.md proves from the cited DFI ladder
and minimality statements that K_S is acyclic whenever Λ has finite global
dimension and M has full support. If every K_S vertex has height≤3, all
Hom_R(M,V) have projective dimension≤3. Direct bounds on these projective
dimensions are equally sufficient; the long-tail arguments below use this
alternative for some sources. For selected V, the minimal almost
split map gives the simple Λ-module two additional projective terms, so
its projective dimension is≤5. This yields gl.dimΛ≤5. The same note handles
zero kernels, absent R-summands and exclusion of global dimension0.

## Uniform strip ingredient

The ordinary-strip frontier formula is in homological/interior.md. The
constructing proof in homological/acyclic-strip-reduction.md, using the
separately authored fresh/unit-square-image-height.md, proves:

    For any selected subset of the bi-infinite two-row strip, if its
    adjacent-join kernel graph is acyclic, every vertex has height≤3
    and every proper kernel image has height≤2.

This includes one-sided frontiers and empty tails. Its proof is symbolic;
exploratory finite censuses and SMT runs are not proof dependencies.

## Boundary transfers

Root/generic-rank-obstruction.md excludes the even NN right-fork case for
full-support M with finite gl.dimΛ. It uses localization of a finite
projective resolution and the source's explicit generic-rank table.

A B arm (both vertices selected) can be removed from the unselected
recurrence; the other arm is one ordinary strip column. CC/DD and odd
endpoints are unfolded by the reflection constructions in
root/reflective-strip-cover.md (with its sign-coherence ingredient in
root/even-fixed-row-unfolding.md and the separate odd/left interfaces by
fresh). Source-orbit superposition and path lifting transfer the strip bound
through both endpoints simultaneously.

The paper constructing author proves in papers/dfi-cd-transparent-boundary.md
that CD is an empty ordinary-strip tail, with exact free-fork source impulses
and harmless farther source clones. The root reflection note composes this
interface with the preceding endpoint types.

The same author proves in papers/dfi-cn-masked-boundary.md that CN/DN with
at least one terminal strip vertex selected reduce to an ordinary core and
no-incoming source clones; both terminals selected instead yield a kernel
cycle. A composition with the other endpoint still uses the stated interface.

Fresh's source-sensitive fresh/cn-both-free.md proves that a selected inner
q forces a cycle, while an unselected q makes X,q,Y,C2,D1 have no incoming
kernel edges. If the other inner vertex p is selected, its exact local
CN→CC conversion composes with any opposite boundary. The remaining right
case has p,q,X,Y all unselected. The left occurrence of this case was already
handled by induction.

The endpoint-only reduction in homological/cn-endpoint-only-reduction.md
supplies an occupied ordinary column even when the original physical strip
has no selected vertex: the full-support rank condition forces an ordinary
column zero after removing a selected left arm. Thus in the remaining case
let h be the rightmost occupied ordinary column, and put d=L−h.

The completed incoming-D2 criterion in homological/cn-incoming-d2.md says
that D2 receives a proper kernel edge precisely when column h contains
a_h for even d, or b_h for odd d. The incoming branch is completed in
fresh/cn-incoming-tail.md. Odd d forces a self-cycle; a full column h with
even d forces a two-cycle. The remaining incoming case has even d,
a_h selected and b_h free. Its induced core-plus-D2 recurrence agrees
with the ordinary cap in root/cn-even-cap-bridge.md, independently of the
opposite boundary. The ordinary-strip theorem gives core height≤3 and
D2 height≤2. For other original tail sources, use the larger selected
module T=M⊕b_h⊕D2: the full wall h and CD right end yield T-approximation
kernels in add(C1,D2) and middle terms in add(a_h,b_h,C1,D2). Applying
Hom(M,−) gives projective dimension≤3 for every remaining source.

In the no-incoming-D2 branch, the rightmost occupied column has only b_h
selected when d is even, or only a_h selected when d is odd. The even case
is now completed by homological/cn-no-incoming-even-cap.md and
fresh/cn-even-w-additive-enlargement.md. The core and E=a_(h+1) are exactly
the row-exchanged ordinary cap; hence the core has Hom-projective dimension
at most3 and E at most2. Enlarge to T=M⊕a_h⊕E. The generating-function
calculation for its right tail proves that every T-approximation kernel
lies in add(E,C1), while the middle lies in add(a_h,b_h,E,C1). Applying
Hom(M,−) gives the remaining source bounds≤3.

The odd case with an ordinary left core is proved in
homological/cn-no-incoming-odd-core.md. It compares the core frontier to
a CC reflector, identifies the additional kernel κ, bounds D2 by2 and
compresses the reflector to distance two. The conditional all-source
extension in fresh/cn-odd-w-source-extension.md then supplies the desired
Hom bounds whenever the core≤3 and D2≤2 bounds have been established.

MISSING: composition of that odd-core construction with an opposite
physical reflective endpoint. The long auxiliary CC graph can have tail
cycles absent from the original graph, so global acyclicity cannot simply
be transferred to it. The proposed two-sided frontier localization was
not completed before the owner's pivot and is not a theorem. The full
DFI conjecture remains open in this record; neither numerical samples nor
the other completed boundary cases fill this gap.

## Evidence limits

All new symbolic arguments are at proved/agent level at their stated scopes.
The target source and current-status screen were completed earlier the same
day and reused, with no exact prior resolution located in recorded coverage.
The accepted manuscript retains the conjecture. This is not an exhaustive
priority claim. No independent audit or owner checking is asserted.
