# Aoki's tilting criterion and the scope of the HRS application

Date: 2026-09-05T12:41:11+09:00
Agent: Codex (GPT-6)

Status: proved/literature for Aoki's statements specified below;
proved/agent for the comparison with the previously recorded HRS theorem.
This corrects attribution, not the statements or proofs of claims 52--53.

## Exact source comparison

Toshitaka Aoki, *Classifying torsion classes for algebras with radical
square zero via sign decomposition*, arXiv:1803.03795v2, local source
`references/items/arxiv/1803.03795v2/source/arxiv-source.tex`:

- Lines 539--554 define sign strata by simple membership for arbitrary
  finite-dimensional algebras and identify the interval endpoints.
- Lines 129--141 state a classification of **all** torsion classes in each
  stratum of a radical-square-zero algebra through faithful torsion classes
  of an associated hereditary algebra. The classification also gives the
  support-tau-tilting/tilting correspondence. Its scope is not restricted
  to functorially finite torsion classes.
- Lines 595--611 identify the functorially finite part of a sign stratum
  with the corresponding stratum of two-term silting complexes.
- The unlabelled proposition and proof at lines 1893--1937 give the
  following equivalence, assuming radical square zero but imposing **no
  global-dimension bound**. For a sign vector epsilon, the conditions are:

      e^{epsilon,-} A e^{epsilon,+} = 0;
      every two-term silting complex of this sign is tilting;
      some two-term silting complex of this sign is tilting.

In our right-module convention, with I the vertices of positive sign,
the corner condition says that there is no arrow from I^c to I. This is
exactly the predecessor-closed condition in claim 52. Indeed e_i A e_j
contains paths from i to j, and for radical-square-zero algebras with
distinct endpoints only arrows remain.

Aoki's proof identifies Hom(T,T[-1]) in the homotopy category with
Hom_A(T^0,T^{-1}): both differentials and cross maps are radical, so
their composites vanish. The projective supports of the two terms then
give exactly the stated corner condition. Thus the same condition was
already known for two-term tilting complexes, in greater algebraic scope.

The translation from this result to HRS derived equivalence for
functorially finite torsion pairs is explicitly recalled in Sergio Pavon,
*Detecting derived equivalences with the CHZ criterion*,
arXiv:2509.12983v2, local file
`source/2026-03-06_DetectingDerivedEquivalencesWithTheCHZCriterion.tex`,
lines 1613--1622 (there attributed to Psaroudakis--Vitoria, Proposition 5.1).

## What the recorded application adds

[The HRS proof note](2026-09-05-122637-simple-tests-and-infinite-hrs-mutation-obstructions.md)
establishes the same predecessor criterion for **arbitrary torsion pairs**
when A=kQ/J^2 and gldim A<=2. Consequently the comparison has two axes:

| Statement | Torsion pairs | Global dimension |
| --- | --- | --- |
| Aoki's tilting criterion, through the HRS correspondence | Functorially finite | Unrestricted |
| Claim 52's HRS criterion | Arbitrary | At most two |

In the common scope the criterion is already Aoki's. The recorded theorem
extends its applicability to torsion pairs outside the functorially finite
part, with an additional hypothesis on A. It does not subsume Aoki's
classification through hereditary algebras. A separate novelty search
would be needed before claiming that this extension or the maximal-chain
and infinite-cover-path applications are absent from the literature.

The sufficient direction of our proof, using a support decomposition of
each module, already holds for arbitrary torsion pairs over any bound
quiver algebra when I is predecessor-closed. The unresolved step toward
removing the dimension bound is therefore necessity for arbitrary torsion
pairs over radical-square-zero algebras.

There is also a broader connection with the finite-module theory. If
S is the direct sum of all simple modules, the map T |-> t_T(S) records
exactly Aoki's sign vector. Replacing S by a fixed finite-dimensional M
gives Pavon's torsion-part interval partition. Our finiteness theorem
makes that partition finite, and claim 51 gives finite Ringel brick tests
for its parts. Thus the general application extends the choice of test
module in sign decomposition; the interval construction itself is already
Pavon's. For G=A direct-sum DA and gldim A<=2 these tests detect HRS derived
equivalence, whereas simple membership alone can fail outside the
radical-square-zero setting.

## Canonical implications

The prior comparison cited Aoki's sign partition but omitted his explicit
two-term tilting criterion. The ledger and claim 52's evidence now record
this closer overlap. Claims 51--53 keep their mathematical statements and
agent-proof status; no novelty claim is attached to the functorially finite
case of the predecessor criterion.
