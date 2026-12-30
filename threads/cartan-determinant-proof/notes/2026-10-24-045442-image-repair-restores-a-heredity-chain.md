# The image repair restores a heredity chain

Date: 2026-10-24T04:54:42+09:00
Agent: /root/graded_realization; recorded by /root
Status: verified-computationally over GF(2) for the displayed presentations
and ideal dimensions; proved/agent for the deductions below. No independent
proof audit or owner check.

The repaired corner is not the ADR algebra of gr R, after correcting for
opposite conventions. It is, however, a weighted associated graded algebra
of both ADR(R) and ADR(gr R). It is also split quasi-hereditary. The image
repair restores the first heredity layer: a multiplication map whose kernel
had dimension fifteen becomes an isomorphism.

These facts explain the fixed successful repair. They do not prove that a
finite canonical image family repairs every finite-global-dimension algebra.
Indeed, quasi-heredity cannot be the universal target structure for a
Cartan-preserving construction.

## Objects and supported computation

Work over k=GF(2). Put

```text
R=k<x,y>/(x²,y³,yx−xy²),       R0=gr_rad R=k<x,y>/(x²,yx,y³).
```

Here ADR(T) means QPA's opposite endomorphism algebra of the direct sum of
radical quotients of the right T-module T. The source algebra A=ADR(R)
has dimension 48. The fifteen-object construction and its extra image
H=(2,2,1,0) are specified in

- [2026-10-24-042812-one-projective-map-image-repairs-the-graded-corner.md](2026-10-24-042812-one-projective-map-image-repairs-the-graded-corner.md);
- the old singular presentation is in
  [2026-10-24-042529-a-fibonacci-syzygy-system-and-its-missing-source-image.md](2026-10-24-042529-a-fibonacci-syzygy-system-and-its-missing-source-image.md).

Write D15=B15^op and D14=B14^op. This is the handedness in which their
right-module projective dimensions can be compared with QPA's ADR algebras.
Neither old corner construction is rerun here; their certified presentations
are the inputs. The tiny verifier independently constructs R0 by QPA's
AssociatedGradedAlgebra and constructs ADR(R0) by the supported ADR routine.
This is new structural computation, not a second proof audit.

D15 has vertices v1,v2,v3,v4 in the old order P3,P2,P1,P0 and arrows

```text
a1,a2:v1→v2,  a3:v2→v1,  a4:v2→v3,  a5:v2→v4,
a6:v3→v2,     a7:v3→v4,  a8:v4→v3.
```

With b=a5a8a6, its relations are

```text
a1a3, a2a3, a2a4, a2a5, a4a6, a4a7, a7a8, a3a1+b.
```

D14 has the same arrows but replaces the last relation by

```text
a3a1, a1b, ba3, b².
```

All four algebras D14,D15,ADR(R),ADR(R0) have dimension 48 and the same
Cartan matrix after reversing the ADR vertex order.

## A weighted ADR degeneration, but not an isomorphism

Name the ADR arrows c1,...,c8 as in the certificate. Reverse its vertex
order and identify

```text
(c1,c2,c3,c4,c5,c6,c7,c8) ↦ (a8,a7,a6,a5,a4,a3,a2,a1).
```

Give the ADR arrows the weights

```text
(w(c1),...,w(c8))=(1,2,2,2,2,2,5,3).
```

For either ADR algebra, let F^r be the span of images of paths of weight at
least r. This is a finite descending multiplicative filtration: all weights
are positive, and sufficiently long paths vanish. For a relation, its
lowest-weight part therefore vanishes in gr_F.

The following eight initial forms generate the displayed ideal of D15.
The left column consists of actual relations in the supported ADR
presentations; the right column is the lowest-weight part after relabeling.

| ADR relation | Initial relation in the a-arrows |
| --- | --- |
| c2c1+c3c5 | a7a8 |
| c5c2 | a4a7 |
| c5c3+c6c7 | a4a6 |
| c7c5 | a2a4 |
| c7c6 | a2a3 |
| c8c6 | a1a3 |
| c6c8+c4c1c3 | a3a1+a5a8a6 |
| c7c4 in ADR(R0) | a2a5 |
| c7c4+c8c4c1c2 in ADR(R) | a2a5 |

The last two rows are alternatives for the eighth relation. Their weights
in ADR(R) are seven and eight. In the other nontrivial comparisons the
weights are 3<4, 4<7, and 5=5, respectively.

Consequently there is a surjective graded homomorphism

```text
D15 → gr_F ADR(R0),       and similarly D15 → gr_F ADR(R).
```

Each source and target has dimension 48, so both maps are isomorphisms.
This proves an actual weighted-degeneration relation to ADR(gr R). It does
not assert that taking an arbitrary associated graded preserves global
dimension; here the target's heredity chain is checked separately below.

Despite this relation, D15 is not isomorphic to ADR(R0). The four
indecomposable right-projective dimensions are distinct, so an isomorphism
must match the projective labels. The irreducible spaces P2→P1 and P1→P2
are both one-dimensional. Their product in rad²/rad³ is an isomorphism
invariant. In D15 it is a4a6=0. In ADR(R0) it is c5c3, whose degree-two
class is nonzero; QPA checks this in AssociatedGradedAlgebra(ADR(R0)).
Thus no change of arrow basis or addition of higher radical terms can
identify these algebras. Since they are split basic, they are not Morita
equivalent either. The same conclusion applies to B15 versus the opposite
of QPA's ADR(R0), the corresponding left-module convention.

## The exact heredity chain

We use the following elementary dimension test. Let T be a finite-dimensional
split algebra, e a primitive idempotent, and eTe=k. Multiplication gives a
surjection

```text
Te tensor_k eT → TeT.
```

If dim(TeT)=dim(Te) dim(eT), this is an isomorphism. Hence TeT is projective
as a left T-module, is idempotent, and satisfies
(TeT)(rad T)(TeT)=0 because e(rad T)e=0. Thus it is a heredity ideal.
Conversely, if TeT is a heredity ideal, the displayed map splits onto a
projective generated by Te; applying e shows that its projective
multiplicity is dim(eT), so the map is an isomorphism. The dimension test
is therefore exact in this setting.

QPA computes T/TeT by QuiverAlgebraOfAmodAeA. Ideal dimensions are obtained
by subtracting the quotient dimension. The row and column sums of the
QPA Cartan matrix give dim(eT) and dim(Te). No replacement algebra engine
or custom matrix-rank implementation is used.

Successively delete v1,v2,v3,v4 in D15. At every stage the primitive corner
has dimension one, and the exact data are

| dim T | dim(eT) | dim(Te) | dim(TeT) | dim(T/TeT) |
| ---: | ---: | ---: | ---: | ---: |
| 48 | 7 | 4 | 28 | 20 |
| 20 | 5 | 3 | 15 | 5 |
| 5 | 2 | 2 | 4 | 1 |
| 1 | 1 | 1 | 1 | 0 |

This is a complete split heredity chain. The same dimensions occur in
ADR(R) and ADR(R0), deleting vertices in the corresponding reverse order.
Thus the repair restores a familiar ADR-type heredity flag, although its
multiplication is not that of ADR(R0).

For D14 the first primitive corner is still k and the multiplication
source still has dimension 7·4=28. But its image D14eD14 has dimension
13, leaving a 35-dimensional quotient. The first heredity layer fails
with a fifteen-dimensional kernel. The old singular module U=a1D14 has
dimension five. In path bases the kernel is U³: the identity row has zero
kernel, while the three incoming rows a3,a6a3,a8a6a3 each kill a copy of U.
The relation a3a1=b restored by adding H makes all three rows injective.
This is the structural meaning of the previously observed syzygy repair.

## A precise filtered-heredity criterion

Let A be a finite-dimensional split basic algebra over any field. Let F be
a finite descending multiplicative filtration with F^0A=A and
F^1A=rad A, and let B=gr_F A. Assume e is a primitive idempotent such that
I=AeA is a heredity ideal and eAe=k. The idempotent is placed in degree zero.
Give I,Ae,eA their induced filtrations. Define

```text
δ_e(F)=dim_k I − dim_k BeB.
```

Then δ_e(F) is nonnegative, and the following conditions are equivalent:

1. δ_e(F)=0.
2. Multiplication Be tensor_k eB→BeB is an isomorphism.
3. BeB=gr_F I inside B.
4. BeB is a heredity ideal of B.

Indeed, gr(Ae)=Be and gr(eA)=eB, and the dimensions of these spaces are
unchanged by grading. Since I is a heredity ideal,
dim I=dim Ae·dim eA. Multiplication in B has image BeB contained in gr I.
Thus its kernel dimension is exactly δ_e(F), proving the first three
equivalences. The preceding heredity dimension test gives the fourth.

Condition 3 has the explicit filtered form

```text
I∩F^rA = sum_(p+q≥r) (F^pA)e(F^qA),    for every r.
```

The right side is the convolution filtration on products through e.
Equality of associated graded subspaces implies this equality by descending
induction because the filtration terminates. Conversely the equality
immediately gives BeB=gr I.

More generally, suppose A has a specified split heredity chain. Require the
same condition at each successive quotient, with its induced filtration.
Once an earlier step is strict, taking its quotient commutes with gr, so
induction gives the corresponding heredity chain in B. Therefore B is
split quasi-hereditary and has finite global dimension. This last finiteness
also follows directly by induction: a heredity ideal is projective, so
modules over the quotient acquire at most one extra projective dimension;
the remaining simple is resolved by its projective and a quotient-module
radical.

For the successful repair, the source first heredity ideal has dimension
28. The old grading has δ=15, and the repaired grading has δ=0; all later
steps also have zero defect. This is a finite rank criterion explaining the
repair. It does not say that adjoining arbitrary images decreases these
defects, or that all projective-map images force their vanishing.

## Scope and the remaining discriminator

Quasi-heredity cannot be a universal outcome of a Cartan-preserving image
construction. The already recorded Happel algebra A3 has finite global
dimension three and Cartan diagonal (2,2); see
[2026-07-24-031018-two-matrix-centralizer-boundary.md](2026-07-24-031018-two-matrix-centralizer-boundary.md),
Section 4. Every finite categorical graded projective corner retains these
diagonal dimensions. A split basic quasi-hereditary algebra must have a
primitive corner k in its first heredity layer. Such a corner is impossible
when both Cartan diagonal entries are two. In particular, the success here
cannot establish a universal reduction to a directed or quasi-hereditary
algebra. This does not obstruct eventual finite global dimension.

Within a prescribed heredity flag, a concrete next discriminator is whether
a positive defect δ can always be reduced by adjoining a selected source
image while keeping the previously restored ideals strict. Neither the
existence of such an image nor monotonicity under enlargement is established.
The entry-image example that only raises global dimension does not settle
this more specific rank question, but this rank question would generalize
the present mechanism only inside the heredity setting.

All the fixed-algebra conclusions extend to any characteristic-two field:
scalar extension preserves the displayed presentations and multiplication
ranks. The split residue algebras preserve the categorical radical powers
in the original H15 construction, as established in the preceding canonical
repair note. ADR commutes with this extension because the radical quotients
and their finite-dimensional Hom spaces do. The weighted initial-form
arguments and the nonzero quadratic class are preserved. This is a deduction
for this example, not a new computation over other fields.

## Reproduction

The [computation manifest](../../../results/cartan-determinant-proof/repair-heredity.md) records the exact verifier invocation, versions, inputs, certificate, and execution result. The existing D14 and D15 presentations are explicit inputs; the expensive original corner construction is not repeated. The theoretical conclusions and characteristic-two extension retain constructing-agent status.

## Canonical implications

The fixed repair in Claim 73 restores a complete split heredity chain and is a weighted ADR degeneration. The filtered-heredity defect gives an exact criterion within a prescribed heredity flag. Neither quasi-heredity nor this flag can be required universally in a Cartan-preserving proof; the full CDC goal remains open.
