# Correcting the Serre classification by passing to the idempotent completion

Date: 2026-12-16T10:42:47+09:00
Agent: Codex /root
Status: proved/agent, no independent audit or owner check.

## Statement

For a locally small additive category A put K = Kar(A), the idempotent
completion, and identify A with its replete image. Let M be the greatest
exact structure on K, given by stable short exact sequences. This use of
[Crivei](https://arxiv.org/abs/1106.1606v1), `source/arxiv-source.tex`
lines 352–355, is legitimate since K is idempotent complete.

Write h_U = K(−,U) and F_d = coker(h_B → h_C) for d : B → C.
Let D consist of the contravariant defects F_d of M-deflations, up to
isomorphism. It is abelian. Exact structures on A in inclusion order
correspond to the Serre subcategories H of D with the following property.

> For every M-conflation U → V → W with U,W in A and defect in H,
> the object V belongs to A.

Equivalently, exclude the defects of all such sequences whose middle
term lies outside A. This is a downward closed family of Serre
subcategories. The inverse selects on A the M-conflations with defect
in H. For large A use classes, with all functor operations taken pointwise.
There is no assertion that the collection of structures is a set.

For the [Kronecker example](2026-12-16-104247-rump-and-two-incompatible-kronecker-exact-structures.md), K is the entire representation
category. Up to isomorphism there is a single forbidden sequence with both
ends in A, the one through Z with ends T,S. The split sequences with a
zero end and middle Z have their other end outside A. Thus the restriction
amounts to avoiding one defect. The two allowable Serre subcategories
arising from E₁,E₂ have no allowable common upper bound.

## Completion and restriction

The standard exact structure on K induced by a structure E on A consists
of direct summands of E-conflations, taken as diagrams in K. See
[Bühler](https://arxiv.org/abs/0811.1480v2), `source/exact.tex` lines
1998–2039, 1011–1027, 3502–3509. Here are details including descent.

Limits and colimits already present in A are preserved in K by the
retract test. Thus the summands are kernel–cokernel pairs. The split
sequences are included by adding complements. For composition of two
deflations with intermediate object V, complete the first and second
to E-deflations with intermediate objects V ⊕ V' and V ⊕ V'' respectively.
Add the identity on V ⊕ V'' to the first and on V ⊕ V' to the second.
Permute these intermediate summands to match the designated V's. The
permutation is a map of A by fullness. Their composite in E contains
the desired composite as a summand, and its kernel decomposes accordingly
by splitting the induced idempotent in K. For pullback, complete the
deflation to an E-deflation d ⊕ d' and the testing map to t ⊕ 0 by
adding a complement to its source. Form the pullback in A. Its universal
property in K induces an idempotent on the pullback object projecting
onto the d,t components. Its image supplies the required pullback and
the corresponding summand of the conflation. Dual arguments give the
inflation axioms.

If a summand sequence has both ends in A, pull the original E-conflation
back along the inclusion of its right summand and push out along the
projection onto its left summand. Both maps are in A. In K the first
operation retains an extra split left summand and the second removes it.
Thus the desired summand sequence is isomorphic to an E-conflation.
This proves extension closure and recovers E on A.

Conversely any exact structure on K making A extension-closed restricts
to A. Every conflation in K for this structure can be enlarged by split
sequences on complements of its two ends until both ends lie in A. The
new middle lies there too. Taking summands therefore recovers the
structure on K, since actual direct summands of conflations are conflations
by the obscure axiom. Both operations preserve inclusion.

## The fixed ambient structure and its defects

The fixed-structure classification is the part of
[Enomoto, arXiv:2005.13381v1](https://arxiv.org/abs/2005.13381v1)
that is needed here. See `source/arxiv-source.tex` lines 254–266,
728–768. The appeal to Rump in lines 770–785 is unnecessary on K.
For clarity the pointwise proof below expands the n=1 argument in the
question collection
lines 2971–3006 with M fixed on K.

For any exact structure, every finitely generated subfunctor of a defect
is a defect. Lift a representable generator through h_C and pull d back
along the resulting map. The defect of the pullback is precisely the
image, by the universal property. The quotient is the defect of the row
(d,t) with t the lifting map, a deflation by adding an identity and
composing with a split epimorphism. In particular these functors are
coherent, meaning finitely presented with every finitely generated
subfunctor finitely presented. For a map between defects its image is
finitely generated, hence finitely presented. Its kernel is finitely
generated too, by taking a representable cover of the source and using
finite presentation of the image (or Schanuel comparison). Thus kernels
and cokernels are computed pointwise among defects.

Defects are extension-closed. Given a pointwise extension of H₀ by F,
choose deflations d : B → C and p : V → W presenting H₀ and F.
Lift h_C → H₀ to the extension and add h_W → F to obtain an epimorphism
from h_(C⊕W) to the extension. The composite with h_(d⊕1_W) lands in
F and surjects onto it. Lift this last map to h_W and pull p back
along the corresponding map B ⊕ W → W to obtain a deflation q.
The image of h_q is the kernel of h_(B⊕W) → F. Hence the defect of
(d ⊕ 1_W)q is the given extension. This proves in particular that
defects of any smaller structure form a Serre subcategory of D.

Conversely select M-conflations with defects in a Serre subcategory H.
Pullbacks give subobjects. Pushouts give quotients since the map of
middle terms over the common right end enlarges the image in h_C.
For composable M-deflations f,g the pointwise sequence

    0 → F_f / im(h_(ker g) → F_f) → F_(gf) → F_g → 0

proves composition closure. The dual calculation applies to inflations.
Indeed reversing a conflation identifies contravariant with covariant
defects by the exact contravariant duality F ↦ Ext²(F,h_−). The
length-two representable resolution given by the conflation computes it,
and the kernel–cokernel conditions give vanishing in degrees zero and
one. Reversing again recovers the original resolution, naturally by
projective comparison. The long exact sequence gives exactness. Thus H
transports to a Serre subcategory on the opposite side. Split sequences
have zero defect, so all axioms hold.

Finally suppose an M-deflation d has the same defect as a deflation p
of a smaller structure. Lift the isomorphism on defects using the
representable covering F_d. Pull p back along that lift. The resulting
deflation factors through d since its composite into F_d vanishes.
As d has a kernel, the obscure axiom in the smaller structure gives d
there. This proves recovery. All lifts, kernels and comparisons above
use evaluation and finite representable presentations, so natural
transformation sets used in the proof are small even for locally small K.

Combining the two correspondences gives exactly the stated condition.

## Canonical implications

ENO-050 retains an affirmative classification with this correction at
n=1. The unrestricted poset assertion in Enomoto's Corollary 4.3
(arXiv v1, label `cor:exact`) fails even on a small skeleton, since the
poset of **all** Serre subcategories of any abelian category has a top.
The fixed extriangulated structure theorem is separate. This corrects
the n=1 use in the [earlier audit](../../enomoto-questions/notes/2026-09-12-213900-higher-exact-structure-proof-audit.md).
